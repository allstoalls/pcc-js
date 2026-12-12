# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsString_13324____0552126cf9 = False
def fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, local_t2p_l668_105b601752_0):
    "Generated function: fn_t2p_rt_core_ts_jsString_13324____0552126cf9"
    global _linked_fn_t2p_rt_core_ts_jsString_13324____0552126cf9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsString_13324____0552126cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsString_13324____0552126cf9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l668_105b601752_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l668_105b601752_0, _leaf_result))

def fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0"
    with state._heap.frame(state, (local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l694_4663863b8a_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l694_4663863b8a_2
                            value_5 = local_t2p_l692_134db50d7d_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l692_134db50d7d_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l694_4663863b8a_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = local_t2p_l693_291882e2f9_1.get()
                                value_21 = value_19 == value_20
                                if value_21:
                                    try:
                                        value_22 = local_t2p_l694_4663863b8a_2
                                        return value_22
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
                                value_23 = local_t2p_l694_4663863b8a_2
                                value_24 = value_23 + 1.0
                                local_t2p_l694_4663863b8a_2 = value_24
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
                value_25 = -(1.0)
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

def fn_t2p_rt_core_ts_argumentAlias_25201____da00df1f7d(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_argumentAlias_25201____da00df1f7d"
    with state._heap.frame(state, (local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l768_78a200b398_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_798546d244897c(value_5, False)
                local_t2p_l770_844ab64cac_6 = value_6
                _roots.scopes[-1].append(local_t2p_l770_844ab64cac_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l770_844ab64cac_6
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 31
                if value_11:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l771_ef86241590_11 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_13 = local_t2p_l771_ef86241590_11
                                    value_14 = local_t2p_l770_844ab64cac_6
                                    if value_14.tag != 31:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[0].get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = len(value_16.cells)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    value_19 = float(value_18)
                                    value_20 = value_13 < value_19
                                    value_21 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_21:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_22 = local_t2p_l770_844ab64cac_6
                                            if value_22.tag != 31:
                                                raise PortableFault(1, None)
                                            value_23 = value_22.cells[0].get()
                                            if value_23 is None:
                                                raise PortableFault(1, None)
                                            value_24 = value_23.get()
                                            value_25 = local_t2p_l771_ef86241590_11
                                            value_26 = value_25
                                            if math.isnan(value_26):
                                                value_26 = 0
                                            elif math.isinf(value_26):
                                                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                            else:
                                                value_26 = int(value_26)
                                            value_27 = int(value_26) & ((1 << 64) - 1)
                                            if value_27 < 0 or value_27 >= len(value_24.cells):
                                                raise PortableFault(1, None)
                                            value_28 = value_24.cells[value_27].get()
                                            local_t2p_l772_01e028b4d2_28 = value_28
                                            _roots.scopes[-1].append(local_t2p_l772_01e028b4d2_28)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_30 = local_t2p_l772_01e028b4d2_28
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                                            value_33 = value_32
                                            if value_32:
                                                value_34 = local_t2p_l772_01e028b4d2_28
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                                value_37 = local_t2p_l769_9461ad846f_1.get()
                                                value_38 = value_36 == value_37
                                                value_33 = value_38
                                            if value_33:
                                                def value_39():
                                                    nonlocal local_t2p_l771_ef86241590_11
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l771_ef86241590_11
                                                        return (value_40,)
                                                _forwarded = value_39()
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
                                        value_41 = local_t2p_l771_ef86241590_11
                                        value_42 = value_41 + 1.0
                                        local_t2p_l771_ef86241590_11 = value_42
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
                value_43 = -(1.0)
                return value_43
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

def fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c"
    with state._heap.frame(state, (local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l785_e1d90031cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l786_6ad99cade3_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_argumentAlias_25201____da00df1f7d(state, value_4, value_6)
                local_t2p_l787_046bc2e8f1_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l785_e1d90031cb_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_798546d244897c(value_11, False)
                local_t2p_l788_cc7389185a_12 = value_12
                _roots.scopes[-1].append(local_t2p_l788_cc7389185a_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l787_046bc2e8f1_7
                value_15 = value_14 >= 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l788_cc7389185a_12
                    value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                    value_20 = value_19 == 31
                    value_16 = value_20
                if value_16:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l788_cc7389185a_12
                            if value_23.tag != 31:
                                raise PortableFault(1, None)
                            value_24 = value_23.cells[0].get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = local_t2p_l787_046bc2e8f1_7
                            value_27 = value_26
                            if math.isnan(value_27):
                                value_27 = 0
                            elif math.isinf(value_27):
                                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                            else:
                                value_27 = int(value_27)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            if value_28 < 0 or value_28 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_29 = value_25.cells[value_28].get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_22 = value_30
                        except PortableFault as value_31:
                            value_21 = value_31
                            value_22 = None
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(3).value = False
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3 = False
def fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3(state, local_t2p_l974_6c445a6902_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3"
    global _linked_fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3 = True
    with state._heap.frame(state, (local_t2p_l974_6c445a6902_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l974_6c445a6902_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l974_6c445a6902_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                    value_12 = value_11 != 3
                    value_5 = value_12
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: array freeze needs array storage")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l974_6c445a6902_0.get()
                    if value_17.tag != 6:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    if value_20.tag != 3:
                        raise PortableFault(1, None)
                    value_21 = value_20.cells[2].get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_16 = value_22
                except PortableFault as value_23:
                    value_15 = value_23
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = None
                try:
                    value_26 = local_t2p_l974_6c445a6902_0.get()
                    if value_26.tag != 6:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                    if value_29.tag != 3:
                        raise PortableFault(1, None)
                    value_30 = value_29.cells[2].get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_25 = value_31
                except PortableFault as value_32:
                    value_24 = value_32
                    value_25 = None
                if value_24 is not None:
                    raise value_24
                value_25._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l974_6c445a6902_0.get()
                    if value_35.tag != 6:
                        raise PortableFault(1, None)
                    value_36 = value_35._read(0)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                    if value_38.tag != 3:
                        raise PortableFault(1, None)
                    value_39 = value_38.cells[2].get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_34 = value_40
                except PortableFault as value_41:
                    value_33 = value_41
                    value_34 = None
                if value_33 is not None:
                    raise value_33
                value_34._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_42 = None
                try:
                    value_44 = local_t2p_l974_6c445a6902_0.get()
                    if value_44.tag != 6:
                        raise PortableFault(1, None)
                    value_45 = value_44._read(0)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_43 = value_46
                except PortableFault as value_47:
                    value_42 = value_47
                    value_43 = None
                if value_42 is not None:
                    raise value_42
                value_43._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l975_343ca477a0_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l975_343ca477a0_47
                            value_50 = local_t2p_l974_6c445a6902_0.get()
                            if value_50.tag != 6:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = len(value_54.cells)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = float(value_56)
                            value_58 = value_49 < value_57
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
                                value_60 = None
                                try:
                                    value_62 = local_t2p_l974_6c445a6902_0.get()
                                    if value_62.tag != 6:
                                        raise PortableFault(1, None)
                                    value_63 = value_62._read(0)
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    value_65 = (value_64._fields[3].get() if value_64._addressed & (1 << 3) else value_64._fields[3])
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = local_t2p_l975_343ca477a0_47
                                    value_68 = value_67
                                    if math.isnan(value_68):
                                        value_68 = 0
                                    elif math.isinf(value_68):
                                        value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                    else:
                                        value_68 = int(value_68)
                                    value_69 = int(value_68) & ((1 << 64) - 1)
                                    if value_69 < 0 or value_69 >= len(value_66.cells):
                                        raise PortableFault(1, None)
                                    value_70 = value_66.cells[value_69].get()
                                    if value_70 is None:
                                        raise PortableFault(1, None)
                                    value_71 = value_70.get()
                                    value_61 = value_71
                                except PortableFault as value_72:
                                    value_60 = value_72
                                    value_61 = None
                                if value_60 is not None:
                                    raise value_60
                                value_61._cell(7).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l974_6c445a6902_0.get()
                                _stmt_stack[-1].append(value_73)
                                if value_73.tag != 6:
                                    raise PortableFault(1, None)
                                value_74 = value_73._read(0)
                                _stmt_stack[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = (value_75._fields[3].get() if value_75._addressed & (1 << 3) else value_75._fields[3])
                                _stmt_stack[-1].append(value_76)
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l975_343ca477a0_47
                                value_79 = value_78
                                if math.isnan(value_79):
                                    value_79 = 0
                                elif math.isinf(value_79):
                                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                else:
                                    value_79 = int(value_79)
                                value_80 = int(value_79) & ((1 << 64) - 1)
                                if value_80 < 0 or value_80 >= len(value_77.cells):
                                    raise PortableFault(1, None)
                                value_81 = value_77.cells[value_80].get()
                                _stmt_stack[-1].append(value_81)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = (value_82._fields[4].get() if value_82._addressed & (1 << 4) else value_82._fields[4])
                                value_84 = not (value_83)
                                if value_84:
                                    try:
                                        value_85 = None
                                        try:
                                            value_87 = local_t2p_l974_6c445a6902_0.get()
                                            if value_87.tag != 6:
                                                raise PortableFault(1, None)
                                            value_88 = value_87._read(0)
                                            if value_88 is None:
                                                raise PortableFault(1, None)
                                            value_89 = value_88.get()
                                            value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            value_92 = local_t2p_l975_343ca477a0_47
                                            value_93 = value_92
                                            if math.isnan(value_93):
                                                value_93 = 0
                                            elif math.isinf(value_93):
                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                            else:
                                                value_93 = int(value_93)
                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                                raise PortableFault(1, None)
                                            value_95 = value_91.cells[value_94].get()
                                            if value_95 is None:
                                                raise PortableFault(1, None)
                                            value_96 = value_95.get()
                                            value_86 = value_96
                                        except PortableFault as value_97:
                                            value_85 = value_97
                                            value_86 = None
                                        if value_85 is not None:
                                            raise value_85
                                        value_86._cell(6).value = False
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
                                value_98 = local_t2p_l975_343ca477a0_47
                                value_99 = value_98 + 1.0
                                local_t2p_l975_343ca477a0_47 = value_99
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639 = False
def fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, local_t2p_l976_f1addb610b_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639"
    global _linked_fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639 = True
    with state._heap.frame(state, (local_t2p_l976_f1addb610b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l976_f1addb610b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l976_f1addb610b_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                    value_12 = value_11 == 3
                    value_5 = value_12
                if value_5:
                    try:
                        value_13 = local_t2p_l976_f1addb610b_0.get()
                        if value_13.tag != 6:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                        if value_16.tag != 3:
                            raise PortableFault(1, None)
                        value_17 = value_16.cells[2].get()
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        return value_19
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
                value_20 = _Cell("t2p: this array operation needs its source receiver protocol")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_numberKey_53014____d1d5c8f1c8(state, local_t2p_l981_fdcc19d9fb_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_numberKey_53014____d1d5c8f1c8"
    with state._heap.frame(state, (local_t2p_l981_fdcc19d9fb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l981_fdcc19d9fb_0.get()
                        local_t2p_l982_9f3ce3e41f_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = local_t2p_l982_9f3ce3e41f_2
                    value_5 = value_4 == 0.0
                    if value_5:
                        value_6 = "0"
                    else:
                        value_7 = local_t2p_l982_9f3ce3e41f_2
                        value_8 = _roots.keep(_t2p_float_text(value_7, 64, "Decimal"))
                        value_6 = value_8
                    value_9 = _roots.keep(value_6)
                value_10 = "" + value_9
                value_11 = value_10 + ""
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f = False
def fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f(state, local_t2p_l990_71e5d6f3a1_0, local_t2p_l991_c63456b38a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f = True
    with state._heap.frame(state, (local_t2p_l990_71e5d6f3a1_0, local_t2p_l991_c63456b38a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l990_71e5d6f3a1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l990_71e5d6f3a1_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_8)
                        local_t2p_l992_84ffb169fd_9 = value_9
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l992_84ffb169fd_9
                    value_12 = value_11 == 0.0
                    if value_12:
                        value_13 = "0"
                    else:
                        value_14 = local_t2p_l992_84ffb169fd_9
                        value_15 = _roots.keep(_t2p_float_text(value_14, 64, "Decimal"))
                        value_13 = value_15
                    value_16 = _roots.keep(value_13)
                value_17 = "" + value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l991_c63456b38a_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_5, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_speciesThis_55815____119721b288(state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1):
    "Generated function: fn_t2p_rt_core_ts_speciesThis_55815____119721b288"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l1003_db9667e87b_0.get()
            value_4 = _storage._copy_37f69ecb266d05(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333 = False
def fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333(state):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f(state)
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(value_4)
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell("AsyncFunction")
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, [value_6])
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = value_9
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_10,))
                            _stmt_stack[-1].append(value_11)
                            local_t2p_l1066_a9cef2f0ee_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l1066_a9cef2f0ee_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1066_a9cef2f0ee_11
                            if value_13.tag != 6:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("AsyncFunction")
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(1.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_15, value_16, value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l1066_a9cef2f0ee_11
                            if value_19.tag != 6:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("prototype")
                            _stmt_stack[-1].append(value_22)
                            value_23 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = value_23
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_21, value_22, value_26, value_27, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_31 = local_t2p_l1066_a9cef2f0ee_11
                            value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                            state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5.value, value_32)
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
                value_33 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5.get()
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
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

def fn_t2p_rt_core_ts_jsCreateNativeReceiver_67_5cb5475b89(state, local_t2p_l1100_f951e1fb31_0, local_t2p_l1101_34f40f1705_1):
    "Generated function: fn_t2p_rt_core_ts_jsCreateNativeReceiver_67_5cb5475b89"
    with state._heap.frame(state, (local_t2p_l1100_f951e1fb31_0, local_t2p_l1101_34f40f1705_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1100_f951e1fb31_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1101_34f40f1705_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36(state, value_5, value_8)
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

_linked_fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36 = False
def fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36(state, local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1):
    "Generated function: fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36"
    global _linked_fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36 = True
    with state._heap.frame(state, (local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1169_09211bbcc4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("prototype")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1171_ea6239606a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1171_ea6239606a_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 6
                if value_11:
                    value_13 = local_t2p_l1171_ea6239606a_7
                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_12 = value_14
                else:
                    value_15 = local_t2p_l1170_35fe6f9258_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                value_17 = _Cell(value_12)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = value_20
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_21,))
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8 = False
def fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8(state, local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1):
    "Generated function: fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8"
    global _linked_fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8, unit_8bbb157562b1, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8 = True
    with state._heap.frame(state, (local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1277_94638e1996_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolValue_93133____e69a985e86(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1279_3218deda96_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1279_3218deda96_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1279_3218deda96_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 5
                if value_11:
                    value_13 = local_t2p_l1279_3218deda96_7
                    if value_13.tag != 5:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_15)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_12 = value_18
                else:
                    value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _stmt_stack[-1].append(value_19)
                    value_12 = value_19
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

_linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e = False
def fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e(state, local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2, local_t2p_l1319_8e6c12d567_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e"
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e, unit_73e301235121, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_875bc87d0e = True
    with state._heap.frame(state, (local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2, local_t2p_l1319_8e6c12d567_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1316_94b83c0777_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 6
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1316_94b83c0777_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8.tag != 6:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                        _stmt_stack[-1].append(value_11)
                        value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                        value_14 = value_13 == 11
                        value_15 = value_14
                        if value_14:
                            value_16 = local_t2p_l1317_65ba9e4b78_1.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                            value_18 = value_17 == 4
                            value_15 = value_18
                        value_19 = value_15
                        if value_15:
                            value_20 = local_t2p_l1317_65ba9e4b78_1.get()
                            _stmt_stack[-1].append(value_20)
                            if value_20.tag != 4:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            value_22 = value_21 == "prototype"
                            value_19 = value_22
                        if value_19:
                            _stmt_stack.append([])
                            try:
                                value_23 = _Cell("Classes may not have a static property named 'prototype'")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                                _stmt_stack[-1].append(value_24)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l1316_94b83c0777_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25.tag != 6:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l1317_65ba9e4b78_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_27, value_30)
                        local_t2p_l1320_0e63055124_31 = value_31
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1320_0e63055124_31
                        value_34 = value_33 >= 0.0
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l1316_94b83c0777_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36.tag != 6:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l1320_0e63055124_31
                            value_42 = value_41
                            if math.isnan(value_42):
                                value_42 = 0
                            elif math.isinf(value_42):
                                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                            else:
                                value_42 = int(value_42)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            if value_43 < 0 or value_43 >= len(value_40.cells):
                                raise PortableFault(1, None)
                            value_44 = value_40.cells[value_43].get()
                            _stmt_stack[-1].append(value_44)
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = (value_45._fields[7].get() if value_45._addressed & (1 << 7) else value_45._fields[7])
                            value_47 = not (value_46)
                            value_35 = value_47
                        if value_35:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l1317_65ba9e4b78_1.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_50)
                                value_52 = "Cannot redefine property: " + value_51
                                value_53 = value_52 + ""
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_54)
                                _stmt_stack[-1].append(value_55)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l1316_94b83c0777_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1317_65ba9e4b78_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l1318_7602cd944c_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l1319_8e6c12d567_3.get()
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(False)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708(state, value_58, value_61, value_64, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996 = False
def fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996(state, local_t2p_l1471_c1b24d0379_0, local_t2p_l1472_3e9a4efca9_1):
    "Generated function: fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996"
    global _linked_fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996 = True
    with state._heap.frame(state, (local_t2p_l1471_c1b24d0379_0, local_t2p_l1472_3e9a4efca9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1471_c1b24d0379_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("includes")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1473_33b15d7068_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1473_33b15d7068_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1472_3e9a4efca9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("includes")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c(state, value_13, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1472_3e9a4efca9_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_110910____2470e3c625(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1474_7692a397d6_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1474_7692a397d6_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1472_3e9a4efca9_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1473_33b15d7068_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_27, value_28, value_34)
                local_t2p_l1475_3ec11760ae_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1473_33b15d7068_7
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1474_7692a397d6_19
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1475_3ec11760ae_35
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_38, value_40, value_42)
                value_44 = value_43 >= 0.0
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_45,))
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2 = False
def fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2(state, local_t2p_l1630_53c0918757_0, local_t2p_l1631_2c12d76c13_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2"
    global _linked_fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2 = True
    with state._heap.frame(state, (local_t2p_l1630_53c0918757_0, local_t2p_l1631_2c12d76c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1630_53c0918757_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_5)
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1631_2c12d76c13_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1632_02766829db_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1632_02766829db_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1632_02766829db_10
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("match")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1633_6d1d37446e_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1633_6d1d37446e_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1633_6d1d37446e_16
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1633_6d1d37446e_16
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1632_02766829db_10
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l1630_53c0918757_0.get()
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l1634_7cf79ce4ca_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l1634_7cf79ce4ca_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_34)
                        _stmt_stack[-1].append(value_35)
                        _roots.operands[0].append(value_35)
                        return value_35
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1630_53c0918757_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_38)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1635_2082b84d04_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1635_2082b84d04_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                _stmt_stack[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l1632_02766829db_10
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l1636_4c9d6a5726_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1636_4c9d6a5726_50)
                    value_53 = value_52
                if value_45 is None:
                    raise PortableFault(1, None)
                value_54 = value_45.invoke(value_46, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l1637_e0c92e45a2_54 = value_54
                _roots.scopes[-1].append(local_t2p_l1637_e0c92e45a2_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l1637_e0c92e45a2_54
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("match")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l1637_e0c92e45a2_54
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l1635_2082b84d04_41
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_69], 1)
                        local_t2p_l1638_d4f7f28a68_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l1638_d4f7f28a68_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_63, value_66, value_74)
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

_linked_fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d = False
def fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d(state, local_t2p_l1670_d1f716a6cc_0, local_t2p_l1671_6371ac42f6_1):
    "Generated function: fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d"
    global _linked_fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d = True
    with state._heap.frame(state, (local_t2p_l1670_d1f716a6cc_0, local_t2p_l1671_6371ac42f6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1670_d1f716a6cc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isWellFormed")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = True
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_8,))
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7 = False
def fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, local_t2p_l1729_d5fb8267a7_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7"
    global _linked_fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7 = True
    with state._heap.frame(state, (local_t2p_l1729_d5fb8267a7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1729_d5fb8267a7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_4)
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1729_d5fb8267a7_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_9)
                        value_11 = "" + value_10
                        value_12 = value_11 + " is not a function"
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a = False
def fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, local_t2p_l1730_05bb28ad5a_0, local_t2p_l1731_c24e0893ea_1, local_t2p_l1732_87c7f8248c_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a"
    global _linked_fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a = True
    with state._heap.frame(state, (local_t2p_l1730_05bb28ad5a_0, local_t2p_l1731_c24e0893ea_1, local_t2p_l1732_87c7f8248c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1730_05bb28ad5a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l1732_87c7f8248c_2.get()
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
                value_8 = local_t2p_l1730_05bb28ad5a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_10)
                local_t2p_l1733_9f592727ef_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1733_9f592727ef_11
                value_14 = value_13 < 0.0
                if value_14:
                    try:
                        value_15 = local_t2p_l1731_c24e0893ea_1.get()
                        value_16 = local_t2p_l1733_9f592727ef_11
                        value_17 = value_15 + value_16
                        local_t2p_l1734_7752b93034_17 = value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1734_7752b93034_17
                        value_20 = value_19 < 0.0
                        if value_20:
                            value_21 = 0.0
                        else:
                            value_22 = local_t2p_l1734_7752b93034_17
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
                value_23 = local_t2p_l1733_9f592727ef_11
                value_24 = local_t2p_l1731_c24e0893ea_1.get()
                value_25 = value_23 > value_24
                if value_25:
                    value_27 = local_t2p_l1731_c24e0893ea_1.get()
                    value_26 = value_27
                else:
                    value_28 = local_t2p_l1733_9f592727ef_11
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

_linked_fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76 = False
def fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, local_t2p_l1778_85a84d4ab1_0, local_t2p_l1779_f7c40e9cf6_1):
    "Generated function: fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76"
    global _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76 = True
    with state._heap.frame(state, (local_t2p_l1778_85a84d4ab1_0, local_t2p_l1779_f7c40e9cf6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l1780_ea4bdc3f08_3 = _roots.bind(_Cell(value_3))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1778_85a84d4ab1_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1778_85a84d4ab1_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("constructor")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1780_ea4bdc3f08_3.value = _storage._store_37f69ecb266d05(local_t2p_l1780_ea4bdc3f08_3.value, value_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1780_ea4bdc3f08_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                        value_16 = value_15 == 6
                        if value_16:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l1780_ea4bdc3f08_3.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell("species")
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l1780_ea4bdc3f08_3.value = _storage._store_37f69ecb266d05(local_t2p_l1780_ea4bdc3f08_3.value, value_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l1780_ea4bdc3f08_3.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                                value_26 = value_25 == 1
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _stmt_stack[-1].append(value_27)
                                        local_t2p_l1780_ea4bdc3f08_3.value = _storage._store_37f69ecb266d05(local_t2p_l1780_ea4bdc3f08_3.value, value_27)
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
                value_28 = local_t2p_l1780_ea4bdc3f08_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l1780_ea4bdc3f08_3.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806(state)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_34, value_36)
                    value_31 = value_37
                if value_31:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l1779_f7c40e9cf6_1.get()
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31(state, value_39)
                            _stmt_stack[-1].append(value_40)
                            local_t2p_l1781_1b4cc8ff69_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l1781_1b4cc8ff69_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l1778_85a84d4ab1_0.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                            value_44 = value_43 == 6
                            value_45 = value_44
                            if value_44:
                                value_46 = local_t2p_l1778_85a84d4ab1_0.get()
                                _stmt_stack[-1].append(value_46)
                                if value_46.tag != 6:
                                    raise PortableFault(1, None)
                                value_47 = value_46._read(0)
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                                _stmt_stack[-1].append(value_49)
                                value_51 = _storage._read_tag_798546d244897c(value_49, _stmt_stack[-1])
                                value_52 = value_51 == 3
                                value_45 = value_52
                            value_53 = value_45
                            if value_45:
                                value_54 = local_t2p_l1781_1b4cc8ff69_40
                                value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                                value_56 = value_55 == 6
                                value_53 = value_56
                            value_57 = value_53
                            if value_53:
                                value_58 = local_t2p_l1781_1b4cc8ff69_40
                                if value_58.tag != 6:
                                    raise PortableFault(1, None)
                                value_59 = value_58._read(0)
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[5].get() if value_60._addressed & (1 << 5) else value_60._fields[5])
                                _stmt_stack[-1].append(value_61)
                                value_63 = _storage._read_tag_798546d244897c(value_61, _stmt_stack[-1])
                                value_64 = value_63 == 3
                                value_57 = value_64
                            if value_57:
                                try:
                                    value_65 = None
                                    try:
                                        value_67 = local_t2p_l1781_1b4cc8ff69_40
                                        if value_67.tag != 6:
                                            raise PortableFault(1, None)
                                        value_68 = value_67._read(0)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                                        if value_70.tag != 3:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.cells[2].get()
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        value_66 = value_72
                                    except PortableFault as value_73:
                                        value_65 = value_73
                                        value_66 = None
                                    value_74 = local_t2p_l1778_85a84d4ab1_0.get()
                                    if value_74.tag != 6:
                                        raise PortableFault(1, None)
                                    value_75 = value_74._read(0)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = (value_76._fields[5].get() if value_76._addressed & (1 << 5) else value_76._fields[5])
                                    if value_77.tag != 3:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.cells[2].get()
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                                    if value_65 is not None:
                                        raise value_65
                                    value_66._cell(1).value = value_80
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
                            value_81 = local_t2p_l1781_1b4cc8ff69_40
                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                            _roots.operands[0].append(value_82)
                            return value_82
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
                value_83 = local_t2p_l1780_ea4bdc3f08_3.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_85)
                value_87 = not (value_86)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = _Cell("object.constructor[Symbol.species] is not a constructor")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_88)
                        _stmt_stack[-1].append(value_89)
                        _roots.operands[0].append(value_89)
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l1780_ea4bdc3f08_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l1779_f7c40e9cf6_1.get()
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _roots.keep(_Vector([value_96], 1))
                        local_t2p_l1782_c3dc9bbc4e_97 = _roots.bind(_Cell(value_97))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = _roots.keep(local_t2p_l1782_c3dc9bbc4e_97)
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_92, value_101)
                _stmt_stack[-1].append(value_102)
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731 = False
def fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731(state, local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731"
    global _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731, unit_3d0c4d3b503e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731 = True
    with state._heap.frame(state, (local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1808_8d3b704df6_1.get()
                value_6 = value_5 >= 9007199254740991.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l1810_149d83d473_3.get()
                                local_t2p_l1811_fc8bc43709_7 = value_7
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = local_t2p_l1811_fc8bc43709_7
                            value_10 = value_9 == 0.0
                            if value_10:
                                value_11 = "0"
                            else:
                                value_12 = local_t2p_l1811_fc8bc43709_7
                                value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                                value_11 = value_13
                            value_14 = _roots.keep(value_11)
                        value_15 = "Flattening " + value_14
                        value_16 = value_15 + " elements on an array-like of length "
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l1808_8d3b704df6_1.get()
                                local_t2p_l1812_08ddfd15f3_17 = value_17
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = local_t2p_l1812_08ddfd15f3_17
                            value_20 = value_19 == 0.0
                            if value_20:
                                value_21 = "0"
                            else:
                                value_22 = local_t2p_l1812_08ddfd15f3_17
                                value_23 = _roots.keep(_t2p_float_text(value_22, 64, "Decimal"))
                                value_21 = value_23
                            value_24 = _roots.keep(value_21)
                        value_25 = value_16 + value_24
                        value_26 = value_25 + " is disallowed, as the total surpasses 2**53-1"
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_27)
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
                        value_29 = local_t2p_l1808_8d3b704df6_1.get()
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
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l1807_3763327257_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l1808_8d3b704df6_1.get()
                        local_t2p_l1813_869e7240c7_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l1813_869e7240c7_33
                    value_36 = value_35 == 0.0
                    if value_36:
                        value_37 = "0"
                    else:
                        value_38 = local_t2p_l1813_869e7240c7_33
                        value_39 = _roots.keep(_t2p_float_text(value_38, 64, "Decimal"))
                        value_37 = value_39
                    value_40 = _roots.keep(value_37)
                value_41 = "" + value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1809_c7c1522d57_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_32, value_44, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l1808_8d3b704df6_1.get()
                value_50 = value_49 + 1.0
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

_linked_fn_t2p_rt_core_ts_arraySplice_151050____e652954524 = False
def fn_t2p_rt_core_ts_arraySplice_151050____e652954524(state, local_t2p_l1924_9bae484bcf_0, local_t2p_l1925_6dd74d721f_1):
    "Generated function: fn_t2p_rt_core_ts_arraySplice_151050____e652954524"
    global _linked_fn_t2p_rt_core_ts_arraySplice_151050____e652954524, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySplice_151050____e652954524:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySplice_151050____e652954524 = True
    with state._heap.frame(state, (local_t2p_l1924_9bae484bcf_0, local_t2p_l1925_6dd74d721f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1924_9bae484bcf_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l1926_14e96e0839_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1926_14e96e0839_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1927_99582d3672_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1927_99582d3672_15.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_22)
                local_t2p_l1928_f233828936_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1928_f233828936_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l1928_f233828936_23 = 0.0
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
                value_27 = local_t2p_l1928_f233828936_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l1928_f233828936_23 = 9007199254740991.0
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
                value_29 = local_t2p_l1925_6dd74d721f_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1928_f233828936_23
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_33, value_35, value_36)
                local_t2p_l1929_4085aa7148_37 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1925_6dd74d721f_1.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = value_43 > 2.0
                if value_44:
                    value_46 = local_t2p_l1925_6dd74d721f_1.get()
                    _stmt_stack[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_50 - 2.0
                    value_45 = value_51
                else:
                    value_45 = 0.0
                local_t2p_l1930_d101fcf8e2_51 = value_45
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1931_a8be34675c_52 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1925_6dd74d721f_1.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_58 == 1.0
                if value_59:
                    try:
                        value_60 = local_t2p_l1928_f233828936_23
                        value_61 = local_t2p_l1929_4085aa7148_37
                        value_62 = value_60 - value_61
                        local_t2p_l1931_a8be34675c_52 = value_62
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l1925_6dd74d721f_1.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = len(value_64.cells)
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        value_67 = float(value_66)
                        value_68 = value_67 > 1.0
                        if value_68:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l1925_6dd74d721f_1.get()
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = 1.0
                                if math.isnan(value_71):
                                    value_71 = 0
                                elif math.isinf(value_71):
                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                else:
                                    value_71 = int(value_71)
                                value_72 = int(value_71) & ((1 << 64) - 1)
                                if value_72 < 0 or value_72 >= len(value_70.cells):
                                    raise PortableFault(1, None)
                                value_73 = value_70.cells[value_72].get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_75)
                                local_t2p_l1931_a8be34675c_52 = value_76
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l1931_a8be34675c_52
                                value_78 = value_77 < 0.0
                                if value_78:
                                    try:
                                        local_t2p_l1931_a8be34675c_52 = 0.0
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
                                value_79 = local_t2p_l1931_a8be34675c_52
                                value_80 = local_t2p_l1928_f233828936_23
                                value_81 = local_t2p_l1929_4085aa7148_37
                                value_82 = value_80 - value_81
                                value_83 = value_79 > value_82
                                if value_83:
                                    try:
                                        value_84 = local_t2p_l1928_f233828936_23
                                        value_85 = local_t2p_l1929_4085aa7148_37
                                        value_86 = value_84 - value_85
                                        local_t2p_l1931_a8be34675c_52 = value_86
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l1928_f233828936_23
                value_88 = local_t2p_l1930_d101fcf8e2_51
                value_89 = value_87 + value_88
                value_90 = local_t2p_l1931_a8be34675c_52
                value_91 = value_89 - value_90
                value_92 = value_91 > 9007199254740991.0
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
                    except (_Return, _Thrown) as _stmt_error:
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
                value_95 = local_t2p_l1927_99582d3672_15.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l1931_a8be34675c_52
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_97, value_99)
                _stmt_stack[-1].append(value_100)
                local_t2p_l1932_807f741944_100 = _roots.bind(_Cell(value_100))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1933_0e7d03d5a6_101 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_103 = local_t2p_l1933_0e7d03d5a6_101
                            value_104 = local_t2p_l1931_a8be34675c_52
                            value_105 = value_103 < value_104
                            value_106 = value_105
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_106:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_107 = local_t2p_l1929_4085aa7148_37
                                            value_108 = local_t2p_l1933_0e7d03d5a6_101
                                            value_109 = value_107 + value_108
                                            local_t2p_l1934_a5aa7af499_109 = value_109
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_111 = local_t2p_l1934_a5aa7af499_109
                                        value_112 = value_111 == 0.0
                                        if value_112:
                                            value_113 = "0"
                                        else:
                                            value_114 = local_t2p_l1934_a5aa7af499_109
                                            value_115 = _roots.keep(_t2p_float_text(value_114, 64, "Decimal"))
                                            value_113 = value_115
                                        value_116 = _roots.keep(value_113)
                                    value_117 = "" + value_116
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    local_t2p_l1935_873eb7d470_119 = _roots.bind(_Cell(value_119))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_121 = local_t2p_l1927_99582d3672_15.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l1935_873eb7d470_119.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_123, value_126)
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l1928_f233828936_23, local_t2p_l1929_4085aa7148_37, local_t2p_l1930_d101fcf8e2_51, local_t2p_l1931_a8be34675c_52, local_t2p_l1933_0e7d03d5a6_101
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l1932_807f741944_100.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_132 = local_t2p_l1933_0e7d03d5a6_101
                                                        local_t2p_l1936_768769824c_132 = value_132
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_134 = local_t2p_l1936_768769824c_132
                                                    value_135 = value_134 == 0.0
                                                    if value_135:
                                                        value_136 = "0"
                                                    else:
                                                        value_137 = local_t2p_l1936_768769824c_132
                                                        value_138 = _roots.keep(_t2p_float_text(value_137, 64, "Decimal"))
                                                        value_136 = value_138
                                                    value_139 = _roots.keep(value_136)
                                                value_140 = "" + value_139
                                                value_141 = _Cell(value_140)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = local_t2p_l1927_99582d3672_15.get()
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = local_t2p_l1935_873eb7d470_119.get()
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_146, value_149)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_131, value_143, value_151)
                                        value_128()
                                    else:
                                        def value_153():
                                            nonlocal local_t2p_l1928_f233828936_23, local_t2p_l1929_4085aa7148_37, local_t2p_l1930_d101fcf8e2_51, local_t2p_l1931_a8be34675c_52, local_t2p_l1933_0e7d03d5a6_101
                                            _stmt_stack.append([])
                                            try:
                                                value_154 = local_t2p_l1932_807f741944_100.get()
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1(state, value_156)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_153()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_158 = local_t2p_l1933_0e7d03d5a6_101
                                value_159 = value_158 + 1.0
                                local_t2p_l1933_0e7d03d5a6_101 = value_159
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l1932_807f741944_100.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("length")
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l1931_a8be34675c_52
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_162, value_163, value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = local_t2p_l1927_99582d3672_15.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l1928_f233828936_23
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l1929_4085aa7148_37
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l1931_a8be34675c_52
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l1930_d101fcf8e2_51
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237(state, value_171, value_173, value_175, value_177, value_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1937_6f7a999de9_180 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_182 = local_t2p_l1937_6f7a999de9_180
                            value_183 = local_t2p_l1930_d101fcf8e2_51
                            value_184 = value_182 < value_183
                            value_185 = value_184
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_185:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l1927_99582d3672_15.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = local_t2p_l1929_4085aa7148_37
                                value_190 = local_t2p_l1937_6f7a999de9_180
                                value_191 = value_189 + value_190
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = local_t2p_l1925_6dd74d721f_1.get()
                                _stmt_stack[-1].append(value_193)
                                if value_193 is None:
                                    raise PortableFault(1, None)
                                value_194 = value_193.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = local_t2p_l1937_6f7a999de9_180
                                value_196 = value_195 + 2.0
                                value_197 = value_196
                                if math.isnan(value_197):
                                    value_197 = 0
                                elif math.isinf(value_197):
                                    value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                else:
                                    value_197 = int(value_197)
                                value_198 = int(value_197) & ((1 << 64) - 1)
                                if value_198 < 0 or value_198 >= len(value_194.cells):
                                    raise PortableFault(1, None)
                                value_199 = value_194.cells[value_198].get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded(state, value_188, value_192, value_201)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_203 = local_t2p_l1937_6f7a999de9_180
                                value_204 = value_203 + 1.0
                                local_t2p_l1937_6f7a999de9_180 = value_204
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
                value_205 = local_t2p_l1927_99582d3672_15.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _storage._copy_37f69ecb266d05(value_205, False)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("length")
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l1928_f233828936_23
                value_210 = local_t2p_l1931_a8be34675c_52
                value_211 = value_209 - value_210
                value_212 = local_t2p_l1930_d101fcf8e2_51
                value_213 = value_211 + value_212
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_207, value_208, value_216)
            except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l1932_807f741944_100.get()
                value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                _roots.operands[0].append(value_219)
                return value_219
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

_linked_fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a = False
def fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1):
    "Generated function: fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a"
    global _linked_fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a = True
    with state._heap.frame(state, (local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1997_acde40acd6_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1997_acde40acd6_3)
                    value_6 = value_5
                local_t2p_l1998_b44d98d499_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1998_b44d98d499_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1995_68253e7ea1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("CreateListFromArrayLike called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                        value_13 = local_t2p_l1998_b44d98d499_6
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
                value_14 = local_t2p_l1995_68253e7ea1_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("length")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_19)
                local_t2p_l1999_8519d420e3_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2000_20f210833c_21 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1999_8519d420e3_20
                value_24 = value_23 > 0.0
                if value_24:
                    try:
                        value_25 = local_t2p_l1999_8519d420e3_20
                        value_26 = local_t2p_l1999_8519d420e3_20
                        if 1.0 == 0.0:
                            value_27 = float('nan')
                        else:
                            try:
                                value_27 = math.fmod(value_26, 1.0)
                            except ValueError:
                                value_27 = float('nan')
                        value_28 = value_25 - value_27
                        local_t2p_l2000_20f210833c_21 = value_28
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
                value_29 = local_t2p_l1999_8519d420e3_20
                if 0.0 == 0.0:
                    value_30 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_30 = 1.0 / 0.0
                value_31 = value_29 == value_30
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l2000_20f210833c_21
                    value_34 = value_33 > 65536.0
                    value_32 = value_34
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1996_356c446084_1.get()
                        value_36 = "t2p: " + value_35
                        value_37 = value_36 + " argument list exceeds the admitted 65536-element resource bound"
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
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
                        value_40 = local_t2p_l1998_b44d98d499_6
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
                    local_t2p_l2001_7ef093e21e_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l2001_7ef093e21e_40
                            value_43 = local_t2p_l2000_20f210833c_21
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
                                value_46 = local_t2p_l1998_b44d98d499_6
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l1995_68253e7ea1_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l2001_7ef093e21e_40
                                        local_t2p_l2002_46b133a14b_51 = value_51
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = local_t2p_l2002_46b133a14b_51
                                    value_54 = value_53 == 0.0
                                    if value_54:
                                        value_55 = "0"
                                    else:
                                        value_56 = local_t2p_l2002_46b133a14b_51
                                        value_57 = _roots.keep(_t2p_float_text(value_56, 64, "Decimal"))
                                        value_55 = value_57
                                    value_58 = _roots.keep(value_55)
                                value_59 = "" + value_58
                                value_60 = value_59 + ""
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_61)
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
                                value_65 = local_t2p_l2001_7ef093e21e_40
                                value_66 = value_65 + 1.0
                                local_t2p_l2001_7ef093e21e_40 = value_66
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
                value_67 = local_t2p_l1998_b44d98d499_6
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

_linked_fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc = False
def fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, local_t2p_l2022_abd7266ad3_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc"
    global _linked_fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc = True
    with state._heap.frame(state, (local_t2p_l2022_abd7266ad3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2022_abd7266ad3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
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
                value_5 = local_t2p_l2022_abd7266ad3_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 1
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2022_abd7266ad3_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("isExtensible")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, value_17)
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
            try:
                value_19 = local_t2p_l2022_abd7266ad3_0.get()
                if value_19.tag != 6:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[8].get() if value_21._addressed & (1 << 8) else value_21._fields[8])
                return value_22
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

_linked_fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec = False
def fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec(state, local_t2p_l2090_40d09093cb_0, local_t2p_l2091_43a546c83e_1, local_t2p_l2092_76ee652a21_2):
    "Generated function: fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec"
    global _linked_fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec = True
    with state._heap.frame(state, (local_t2p_l2090_40d09093cb_0, local_t2p_l2091_43a546c83e_1, local_t2p_l2092_76ee652a21_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2090_40d09093cb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("get")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2093_ff2a4a20bf_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2093_ff2a4a20bf_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2093_ff2a4a20bf_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l2094_42c33c169c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2094_42c33c169c_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2093_ff2a4a20bf_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                local_t2p_l2095_3d3e3e9249_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2095_3d3e3e9249_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2095_3d3e3e9249_18
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("get")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyTrap_169531____68c80fef95(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2096_4af9f99203_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2096_4af9f99203_24
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2094_42c33c169c_13
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2091_43a546c83e_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l2092_76ee652a21_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_31, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2096_4af9f99203_24
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2095_3d3e3e9249_18
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                with _roots.heap.scope_context:
                    try:
                        value_45 = local_t2p_l2094_42c33c169c_13
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        value_47 = _Cell(value_46)
                        value_48 = local_t2p_l2091_43a546c83e_1.get()
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        value_50 = _Cell(value_49)
                        value_51 = local_t2p_l2092_76ee652a21_2.get()
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        value_53 = _Cell(value_52)
                        value_54 = _Vector([value_47, value_50, value_53], 3)
                        local_t2p_l2097_bcef4ff140_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l2097_bcef4ff140_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_41, value_44, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l2098_c450038df6_59 = value_59
                _roots.scopes[-1].append(local_t2p_l2098_c450038df6_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                with _roots.heap.scope_context:
                    try:
                        value_63 = local_t2p_l2094_42c33c169c_13
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        value_65 = _Cell(value_64)
                        value_66 = local_t2p_l2091_43a546c83e_1.get()
                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                        value_68 = _Cell(value_67)
                        value_69 = _Vector([value_65, value_68], 2)
                        local_t2p_l2099_6c4d28240f_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l2099_6c4d28240f_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_62, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l2100_975617c521_74 = value_74
                _roots.scopes[-1].append(local_t2p_l2100_975617c521_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l2100_975617c521_74
                value_77 = _storage._read_tag_37f69ecb266d05(value_76, _roots.operands[-1])
                value_78 = value_77 != 0
                value_79 = value_78
                if value_78:
                    value_80 = local_t2p_l2100_975617c521_74
                    value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell("configurable")
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_82, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_85)
                    value_87 = not (value_86)
                    value_79 = value_87
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l2100_975617c521_74
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("value")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_90, value_91)
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l2100_975617c521_74
                            value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell("writable")
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_96, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_99)
                            value_101 = not (value_100)
                            value_93 = value_101
                        value_102 = value_93
                        if value_93:
                            value_103 = local_t2p_l2098_c450038df6_59
                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l2100_975617c521_74
                            value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("value")
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_105, value_111)
                            value_113 = not (value_112)
                            value_102 = value_113
                        if value_102:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l2091_43a546c83e_1.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_116)
                                value_118 = "'get' on proxy: property '" + value_117
                                value_119 = value_118 + "' is a read-only and non-configurable data property on the proxy target but the proxy did not return its actual value (expected '"
                                value_120 = local_t2p_l2100_975617c521_74
                                value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("value")
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_122, value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_125)
                                value_127 = value_119 + value_126
                                value_128 = value_127 + "' but got '"
                                value_129 = local_t2p_l2098_c450038df6_59
                                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_131)
                                value_133 = value_128 + value_132
                                value_134 = value_133 + "')"
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_135)
                                _stmt_stack[-1].append(value_136)
                                _roots.operands[0].append(value_136)
                                return value_136
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l2100_975617c521_74
                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("get")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_139, value_140)
                        value_142 = value_141
                        if value_141:
                            value_143 = local_t2p_l2100_975617c521_74
                            value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("get")
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_145, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = value_147.tag
                            value_149 = value_148 == 0
                            value_142 = value_149
                        value_150 = value_142
                        if value_142:
                            value_151 = local_t2p_l2098_c450038df6_59
                            value_152 = _storage._read_tag_37f69ecb266d05(value_151, _roots.operands[-1])
                            value_153 = value_152 != 0
                            value_150 = value_153
                        if value_150:
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l2091_43a546c83e_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_156)
                                value_158 = "'get' on proxy: property '" + value_157
                                value_159 = value_158 + "' is a non-configurable accessor property on the proxy target and does not have a getter function, but the trap did not return 'undefined' (got '"
                                value_160 = local_t2p_l2098_c450038df6_59
                                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_162)
                                value_164 = value_159 + value_163
                                value_165 = value_164 + "')"
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_166)
                                _stmt_stack[-1].append(value_167)
                                _roots.operands[0].append(value_167)
                                return value_167
                            except (_Return, _Thrown) as _stmt_error:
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
                value_168 = local_t2p_l2098_c450038df6_59
                value_169 = _storage._copy_37f69ecb266d05(value_168, False)
                _roots.operands[0].append(value_169)
                return value_169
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

_linked_fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908 = False
def fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908(state, local_t2p_l2147_f4b405b5bc_0, local_t2p_l2148_b0c31e9121_1):
    "Generated function: fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908"
    global _linked_fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908 = True
    with state._heap.frame(state, (local_t2p_l2147_f4b405b5bc_0, local_t2p_l2148_b0c31e9121_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2147_f4b405b5bc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2149_7e8e6a5ec7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l2149_7e8e6a5ec7_7
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = local_t2p_l2148_b0c31e9121_1.get()
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        value_16 = _Cell(value_15)
                        value_17 = _Vector([value_13, value_16], 2)
                        local_t2p_l2150_67249b4711_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l2150_67249b4711_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_10, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708 = False
def fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708(state, local_t2p_l2151_c22b369a8e_0, local_t2p_l2152_c7ee8a98fe_1, local_t2p_l2153_4c8d611b52_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708"
    global _linked_fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708 = True
    with state._heap.frame(state, (local_t2p_l2151_c22b369a8e_0, local_t2p_l2152_c7ee8a98fe_1, local_t2p_l2153_4c8d611b52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2151_c22b369a8e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2152_c7ee8a98fe_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2153_4c8d611b52_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0(state, value_9, value_12, value_15)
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

_linked_fn_t2p_rt_core_ts_install_183690____e69ec94e72 = False
def fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, local_t2p_l2195_c3c4fc91dd_0, local_t2p_l2196_3c6419624f_1, local_t2p_l2197_874d0bf6f4_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_install_183690____e69ec94e72"
    global _linked_fn_t2p_rt_core_ts_install_183690____e69ec94e72, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_install_183690____e69ec94e72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_install_183690____e69ec94e72 = True
    with state._heap.frame(state, (local_t2p_l2195_c3c4fc91dd_0, local_t2p_l2196_3c6419624f_1, local_t2p_l2197_874d0bf6f4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2195_c3c4fc91dd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2196_3c6419624f_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2196_3c6419624f_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2197_874d0bf6f4_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_5, value_7, value_13, value_14, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898 = False
def fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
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
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_155844____0f648e2773(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_155844____0f648e2773, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_155844____0f648e2773), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9 = False
def fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toString")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_functionToString_180174___57abd83d02(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_functionToString_180174___57abd83d02, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_functionToString_180174___57abd83d02), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945 = False
def fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5 = False
def fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("some")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySome_145587____670d839906(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySome_145587____670d839906, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySome_145587____670d839906), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f = False
def fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331 = False
def fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186909____a6f3e1b331 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trimStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5 = False
def fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5(state, local_t2p_l2211_88f19e068a_0, local_t2p_l2212_cbd54913f3_1):
    "Generated function: fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5"
    global _linked_fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5 = True
    with state._heap.frame(state, (local_t2p_l2211_88f19e068a_0, local_t2p_l2212_cbd54913f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2211_88f19e068a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("array-keys")
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_7, value_8, value_10)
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

_linked_fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3 = False
def fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3(state, local_t2p_l2262_1bffba8a5f_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3"
    global _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3 = True
    with state._heap.frame(state, (local_t2p_l2262_1bffba8a5f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2262_1bffba8a5f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 5
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2262_1bffba8a5f_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                        return value_8
                    except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2262_1bffba8a5f_0.get()
                if value_9.tag != 5:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                local_t2p_l2263_2b24e2487d_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2263_2b24e2487d_12
                value_15 = _roots.keep(len(value_14.encode('utf-16-le')) // 2)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 <= 128.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2262_1bffba8a5f_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 5:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_21)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l2263_2b24e2487d_12
                        value_24 = value_23.encode('utf-16-le')
                        def value_25(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_26 = value_25(value_24)
                        local_t2p_l2264_adfcef743e_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l2264_adfcef743e_26)
                    value_29 = value_28
                local_t2p_l2265_6a80d3f0f1_29 = value_29
                _roots.scopes[-1].append(local_t2p_l2265_6a80d3f0f1_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l2265_6a80d3f0f1_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = 55.0
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_35 = value_32.cells[value_34].get()
                local_t2p_l2266_ea174b0837_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = local_t2p_l2265_6a80d3f0f1_29
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = local_t2p_l2265_6a80d3f0f1_29
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = value_43 - 56.0
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_47 = value_38.cells[value_46].get()
                local_t2p_l2267_4ea27f0f15_47 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l2266_ea174b0837_35
                value_50 = value_49 >= 55296.0
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l2266_ea174b0837_35
                    value_53 = value_52 <= 56319.0
                    value_51 = value_53
                value_54 = value_51
                if not value_51:
                    value_55 = local_t2p_l2267_4ea27f0f15_47
                    value_56 = value_55 >= 56320.0
                    value_57 = value_56
                    if value_56:
                        value_58 = local_t2p_l2267_4ea27f0f15_47
                        value_59 = value_58 <= 57343.0
                        value_57 = value_59
                    value_54 = value_57
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l2262_1bffba8a5f_0.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60.tag != 5:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_62)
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
                value_64 = local_t2p_l2265_6a80d3f0f1_29
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = 56.0
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_67 < 0 or value_69 < value_67 or value_69 > len(value_65.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_70 = _roots.keep(bytearray())
                for value_71 in range(value_67, value_69):
                    value_72 = _roots.keep(value_65.cells[value_71].get())
                    if not (0 <= value_72 <= 65535) or int(value_72) != value_72:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_73 = int(value_72)
                    value_70.append(value_73 & 255)
                    value_70.append(value_73 >> 8)
                try:
                    value_74 = value_70.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_75 = "Symbol(" + value_74
                value_76 = value_75 + "...<omitted>..."
                value_77 = local_t2p_l2265_6a80d3f0f1_29
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l2265_6a80d3f0f1_29
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = len(value_80.cells)
                value_82 = int(value_81) & ((1 << 64) - 1)
                value_83 = float(value_82)
                value_84 = value_83 - 56.0
                value_85 = value_84
                if math.isnan(value_85):
                    value_85 = 0
                elif math.isinf(value_85):
                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                else:
                    value_85 = int(value_85)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = local_t2p_l2265_6a80d3f0f1_29
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = len(value_88.cells)
                value_90 = int(value_89) & ((1 << 64) - 1)
                value_91 = float(value_90)
                value_92 = value_91
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_86 < 0 or value_93 < value_86 or value_93 > len(value_78.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_94 = _roots.keep(bytearray())
                for value_95 in range(value_86, value_93):
                    value_96 = _roots.keep(value_78.cells[value_95].get())
                    if not (0 <= value_96 <= 65535) or int(value_96) != value_96:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_97 = int(value_96)
                    value_94.append(value_97 & 255)
                    value_94.append(value_97 >> 8)
                try:
                    value_98 = value_94.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_99 = value_76 + value_98
                value_100 = value_99 + ")"
                return value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_collectionNext_207997____91cd936762 = False
def fn_t2p_rt_core_ts_collectionNext_207997____91cd936762(state, local_t2p_l2343_dd5209a7e6_0, local_t2p_l2344_70d877a1d5_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_collectionNext_207997____91cd936762"
    global _linked_fn_t2p_rt_core_ts_collectionNext_207997____91cd936762, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionNext_207997____91cd936762:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionNext_207997____91cd936762 = True
    with state._heap.frame(state, (local_t2p_l2343_dd5209a7e6_0, local_t2p_l2344_70d877a1d5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2343_dd5209a7e6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2343_dd5209a7e6_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l2345_cd29fafb41_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2345_cd29fafb41_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2345_cd29fafb41_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 26
                            value_16 = value_15
                            if value_15:
                                value_17 = local_t2p_l2345_cd29fafb41_10
                                if value_17.tag != 26:
                                    raise PortableFault(1, None)
                                value_18 = value_17.cells[0].get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_22)
                                value_24 = not (value_23)
                                value_16 = value_24
                            if value_16:
                                with _roots.heap.scope_context:
                                    try:
                                        value_25 = local_t2p_l2345_cd29fafb41_10
                                        if value_25.tag != 26:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.cells[0].get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                        local_t2p_l2346_a1a331084c_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l2346_a1a331084c_29)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_31 = None
                                        try:
                                            value_33 = local_t2p_l2345_cd29fafb41_10
                                            if value_33.tag != 26:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.cells[0].get()
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            value_32 = value_35
                                        except PortableFault as value_36:
                                            value_31 = value_36
                                            value_32 = None
                                        if value_31 is not None:
                                            raise value_31
                                        value_32._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = local_t2p_l2346_a1a331084c_29
                                        value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                                        value_39 = value_38 == 3
                                        value_40 = value_39
                                        if not value_39:
                                            value_41 = local_t2p_l2346_a1a331084c_29
                                            value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                                            value_43 = value_42 == 2
                                            value_40 = value_43
                                        value_44 = value_40
                                        if not value_40:
                                            value_45 = local_t2p_l2346_a1a331084c_29
                                            value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                                            value_47 = value_46 == 4
                                            value_44 = value_47
                                        if value_44:
                                            value_49 = local_t2p_l2346_a1a331084c_29
                                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_51)
                                            value_53 = value_52 + " "
                                            value_54 = local_t2p_l2346_a1a331084c_29
                                            value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_56)
                                            value_58 = value_53 + value_57
                                            value_48 = value_58
                                        else:
                                            value_59 = local_t2p_l2346_a1a331084c_29
                                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_61)
                                            value_48 = value_62
                                        local_t2p_l2347_7bbaf5969e_62 = value_48
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l2347_7bbaf5969e_62
                                        value_65 = value_64 + " is not a function"
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_66)
                                        _stmt_stack[-1].append(value_67)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_68 = -(1.0)
                                        return value_68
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
                value_69 = local_t2p_l2343_dd5209a7e6_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l2344_70d877a1d5_1.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_71, value_73)
                return value_74
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99 = False
def fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99(state, local_t2p_l2396_f7888f7815_0):
    "Generated function: fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99"
    global _linked_fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99 = True
    with state._heap.frame(state, (local_t2p_l2396_f7888f7815_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2396_f7888f7815_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l2396_f7888f7815_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 3:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == 0.0
                    value_5 = value_8
                if value_5:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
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
            try:
                value_11 = local_t2p_l2396_f7888f7815_0.get()
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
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

_linked_fn_t2p_rt_core_ts_setSize_218539____93fd822e59 = False
def fn_t2p_rt_core_ts_setSize_218539____93fd822e59(state, local_t2p_l2454_9eb3b13c12_0, local_t2p_l2455_fb9c441385_1):
    "Generated function: fn_t2p_rt_core_ts_setSize_218539____93fd822e59"
    global _linked_fn_t2p_rt_core_ts_setSize_218539____93fd822e59, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setSize_218539____93fd822e59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setSize_218539____93fd822e59 = True
    with state._heap.frame(state, (local_t2p_l2454_9eb3b13c12_0, local_t2p_l2455_fb9c441385_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2454_9eb3b13c12_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("size")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_10,))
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

_linked_fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e = False
def fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e(state):
    "Generated function: fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e"
    global _linked_fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Map")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_mapConstruct_215553____b498a003cf), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l2465_780bb27ad6_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2465_780bb27ad6_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2465_780bb27ad6_10
                            value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("prototype")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l2466_3e6af022c2_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l2466_3e6af022c2_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l2466_3e6af022c2_16
                            value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                            value_20 = value_19 == 6
                            if value_20:
                                try:
                                    value_21 = None
                                    try:
                                        value_23 = local_t2p_l2466_3e6af022c2_16
                                        if value_23.tag != 6:
                                            raise PortableFault(1, None)
                                        value_24 = value_23._read(0)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_22 = value_25
                                    except PortableFault as value_26:
                                        value_21 = value_26
                                        value_22 = None
                                    if value_21 is not None:
                                        raise value_21
                                    value_22._cell(7).value = "Map"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2466_3e6af022c2_16
                                    if value_27.tag != 6:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("get")
                                    _stmt_stack[-1].append(value_30)
                                    def value_31():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapGet_216018____7b07b3645a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_31()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapGet_216018____7b07b3645a, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapGet_216018____7b07b3645a), (state, ))
                                    value_32 = _roots.keep(value_31())
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_29, value_30, value_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l2466_3e6af022c2_16
                                    if value_35.tag != 6:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("set")
                                    _stmt_stack[-1].append(value_38)
                                    def value_39():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_39()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7), (state, ))
                                    value_40 = _roots.keep(value_39())
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_37, value_38, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l2466_3e6af022c2_16
                                    if value_43.tag != 6:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("has")
                                    _stmt_stack[-1].append(value_46)
                                    def value_47():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_47()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f), (state, ))
                                    value_48 = _roots.keep(value_47())
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_45, value_46, value_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l2466_3e6af022c2_16
                                    if value_51.tag != 6:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("delete")
                                    _stmt_stack[-1].append(value_54)
                                    def value_55():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_55()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5), (state, ))
                                    value_56 = _roots.keep(value_55())
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l2466_3e6af022c2_16
                                    if value_59.tag != 6:
                                        raise PortableFault(1, None)
                                    value_60 = value_59._read(0)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("clear")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_63()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mapClear_216674____b451c89b5f), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_61, value_62, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l2466_3e6af022c2_16
                                    if value_67.tag != 6:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("forEach")
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_mapForEach_216934____91f042570c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_mapForEach_216934____91f042570c, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_mapForEach_216934____91f042570c), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_69, value_70, value_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l2466_3e6af022c2_16
                                    if value_75.tag != 6:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("keys")
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_77, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l2466_3e6af022c2_16
                                    if value_83.tag != 6:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("values")
                                    _stmt_stack[-1].append(value_86)
                                    def value_87():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapValues_217620____5558cd233b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_87()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapValues_217620____5558cd233b, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapValues_217620____5558cd233b), (state, ))
                                    value_88 = _roots.keep(value_87())
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_85, value_86, value_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l2466_3e6af022c2_16
                                    if value_91.tag != 6:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._read(0)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("entries")
                                    _stmt_stack[-1].append(value_94)
                                    def value_95():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapEntries_217778____6e8ad165b4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_95()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapEntries_217778____6e8ad165b4, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapEntries_217778____6e8ad165b4), (state, ))
                                    value_96 = _roots.keep(value_95())
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_93, value_94, value_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l2466_3e6af022c2_16
                                    if value_99.tag != 6:
                                        raise PortableFault(1, None)
                                    value_100 = value_99._read(0)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("size")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("get size")
                                    _stmt_stack[-1].append(value_103)
                                    def value_104():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_104()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca), (state, ))
                                    value_105 = _roots.keep(value_104())
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(False)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_101, value_102, value_108, value_110, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l2466_3e6af022c2_16
                                    if value_113.tag != 6:
                                        raise PortableFault(1, None)
                                    value_114 = value_113._read(0)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell("iterator")
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l2466_3e6af022c2_16
                                    value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("entries")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(True)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(True)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_115, value_118, value_124, value_125, value_126, value_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l2466_3e6af022c2_16
                                    if value_129.tag != 6:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._read(0)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("Map.prototype")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_131, value_132)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_134 = local_t2p_l2465_780bb27ad6_10
                            value_135 = _storage._read_tag_37f69ecb266d05(value_134, _roots.operands[-1])
                            value_136 = value_135 == 6
                            if value_136:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l2465_780bb27ad6_10
                                    if value_137.tag != 6:
                                        raise PortableFault(1, None)
                                    value_138 = value_137._read(0)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("Map")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_139, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l2465_780bb27ad6_10
                                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, value_144)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_146 = local_t2p_l2465_780bb27ad6_10
                            value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                            state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.value, value_147)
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
                value_148 = state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.get()
                value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                _roots.operands[0].append(value_149)
                return value_149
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

_linked_fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6 = False
def fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, local_t2p_l2517_e2a291c2ea_0, local_t2p_l2518_949e473cf3_1):
    "Generated function: fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6"
    global _linked_fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6 = True
    with state._heap.frame(state, (local_t2p_l2517_e2a291c2ea_0, local_t2p_l2518_949e473cf3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2519_b42d282cda_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2519_b42d282cda_3)
                    value_6 = value_5
                local_t2p_l2520_16dbdfcc6a_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2517_e2a291c2ea_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2517_e2a291c2ea_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12.tag != 6:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                    _stmt_stack[-1].append(value_15)
                    value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                    value_18 = value_17 == 1
                    value_11 = value_18
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l2517_e2a291c2ea_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l2521_f60809a409_22 = _roots.bind(_Cell(value_22))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2522_df9b567791_23 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l2522_df9b567791_23
                                        value_26 = local_t2p_l2521_f60809a409_22.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = len(value_27.cells)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        value_30 = float(value_29)
                                        value_31 = value_25 < value_30
                                        value_32 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_32:
                                        break
                                    try:
                                        def value_33():
                                            nonlocal local_t2p_l2522_df9b567791_23
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_34 = local_t2p_l2521_f60809a409_22.get()
                                                    if value_34 is None:
                                                        raise PortableFault(1, None)
                                                    value_35 = value_34.get()
                                                    value_36 = local_t2p_l2522_df9b567791_23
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
                                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                                    local_t2p_l2523_477ecb10a0_40 = value_40
                                                    _roots.scopes[-1].append(local_t2p_l2523_477ecb10a0_40)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_42 = local_t2p_l2523_477ecb10a0_40
                                                    value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                                                    value_44 = value_43 == 4
                                                    value_45 = value_44
                                                    if value_44:
                                                        value_46 = local_t2p_l2518_949e473cf3_1.get()
                                                        value_47 = not (value_46)
                                                        value_48 = value_47
                                                        if not value_47:
                                                            value_49 = local_t2p_l2517_e2a291c2ea_0.get()
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = _Cell(value_50)
                                                            _stmt_stack[-1].append(value_51)
                                                            value_52 = local_t2p_l2523_477ecb10a0_40
                                                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = _Cell(value_53)
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = _Cell(True)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, value_51, value_54, value_55)
                                                            value_48 = value_56
                                                        value_45 = value_48
                                                    if value_45:
                                                        with _roots.heap.statement_context:
                                                            value_57 = local_t2p_l2520_16dbdfcc6a_6.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            if value_57 is None:
                                                                raise PortableFault(1, None)
                                                            value_58 = value_57.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = local_t2p_l2523_477ecb10a0_40
                                                            if value_59.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59._read(0)
                                                            value_61 = value_58.capacity
                                                            try:
                                                                value_58.cells.append(_Cell(value_60))
                                                                value_62 = len(value_58.cells)
                                                                value_58.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                                                                if value_58.capacity != value_61:
                                                                    value_58.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                        value_33()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_63():
                                            nonlocal local_t2p_l2522_df9b567791_23
                                            try:
                                                value_64 = local_t2p_l2522_df9b567791_23
                                                value_65 = value_64 + 1.0
                                                local_t2p_l2522_df9b567791_23 = value_65
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_66 = local_t2p_l2520_16dbdfcc6a_6.get()
                            _roots.operands[0].append(value_66)
                            return value_66
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l2517_e2a291c2ea_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _storage._read_tag_37f69ecb266d05(value_67, _roots.operands[-1])
                value_69 = value_68 == 4
                if value_69:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2524_9910aa2a64_69 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_71 = local_t2p_l2524_9910aa2a64_69
                                    value_72 = local_t2p_l2517_e2a291c2ea_0.get()
                                    if value_72.tag != 4:
                                        raise PortableFault(1, None)
                                    value_73 = value_72._read(0)
                                    value_74 = len(value_73.encode('utf-16-le')) // 2
                                    value_75 = int(value_74) & ((1 << 64) - 1)
                                    value_76 = float(value_75)
                                    value_77 = value_71 < value_76
                                    value_78 = value_77
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_78:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l2520_16dbdfcc6a_6.get()
                                        _stmt_stack[-1].append(value_79)
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        def value_81():
                                            nonlocal local_t2p_l2524_9910aa2a64_69
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_82 = local_t2p_l2524_9910aa2a64_69
                                                    local_t2p_l2525_1a196fdb1e_82 = value_82
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_84 = local_t2p_l2525_1a196fdb1e_82
                                                value_85 = value_84 == 0.0
                                                if value_85:
                                                    value_86 = "0"
                                                else:
                                                    value_87 = local_t2p_l2525_1a196fdb1e_82
                                                    value_88 = _roots.keep(_t2p_float_text(value_87, 64, "Decimal"))
                                                    value_86 = value_88
                                                value_89 = _roots.keep(value_86)
                                            return value_89
                                        value_90 = _roots.keep(value_81())
                                        value_91 = "" + value_90
                                        value_92 = value_80.capacity
                                        try:
                                            value_80.cells.append(_Cell(value_91))
                                            value_93 = len(value_80.cells)
                                            value_80.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                                            if value_80.capacity != value_92:
                                                value_80.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_94 = local_t2p_l2524_9910aa2a64_69
                                        value_95 = value_94 + 1.0
                                        local_t2p_l2524_9910aa2a64_69 = value_95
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
                        value_96 = local_t2p_l2518_949e473cf3_1.get()
                        value_97 = not (value_96)
                        if value_97:
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l2520_16dbdfcc6a_6.get()
                                _stmt_stack[-1].append(value_98)
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = value_99.capacity
                                try:
                                    value_99.cells.append(_Cell("length"))
                                    value_101 = len(value_99.cells)
                                    value_99.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                    if value_99.capacity != value_100:
                                        value_99.owner = object()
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
                        value_102 = local_t2p_l2520_16dbdfcc6a_6.get()
                        _roots.operands[0].append(value_102)
                        return value_102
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
                value_103 = local_t2p_l2517_e2a291c2ea_0.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _storage._read_tag_37f69ecb266d05(value_103, _roots.operands[-1])
                value_105 = value_104 != 6
                if value_105:
                    try:
                        value_106 = local_t2p_l2520_16dbdfcc6a_6.get()
                        _roots.operands[0].append(value_106)
                        return value_106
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
                value_107 = local_t2p_l2517_e2a291c2ea_0.get()
                if value_107.tag != 6:
                    raise PortableFault(1, None)
                value_108 = value_107._read(0)
                local_t2p_l2526_f13d5c309f_108 = value_108
                _roots.scopes[-1].append(local_t2p_l2526_f13d5c309f_108)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_110 = local_t2p_l2526_f13d5c309f_108
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                value_112 = (value_111._fields[5].get() if value_111._addressed & (1 << 5) else value_111._fields[5])
                value_113 = _storage._copy_798546d244897c(value_112, False)
                local_t2p_l2527_17ad3f677e_113 = _roots.bind(_Cell(value_113))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l2526_f13d5c309f_108
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = (value_116._fields[10].get() if value_116._addressed & (1 << 10) else value_116._fields[10])
                value_118 = value_117 != ""
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l2526_f13d5c309f_108
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = (value_120._fields[10].get() if value_120._addressed & (1 << 10) else value_120._fields[10])
                        value_122 = "t2p: " + value_121
                        value_123 = value_122 + " own-key enumeration is not translated yet"
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_124)
                        _stmt_stack[-1].append(value_125)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l2520_16dbdfcc6a_6.get()
                        _roots.operands[0].append(value_126)
                        return value_126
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
                value_127 = local_t2p_l2527_17ad3f677e_113.get()
                _stmt_stack[-1].append(value_127)
                value_129 = _storage._read_tag_798546d244897c(value_127, _stmt_stack[-1])
                value_130 = value_129 == 32
                value_131 = value_130
                if value_130:
                    value_132 = local_t2p_l2518_949e473cf3_1.get()
                    value_133 = not (value_132)
                    value_134 = value_133
                    if not value_133:
                        value_135 = local_t2p_l2527_17ad3f677e_113.get()
                        _stmt_stack[-1].append(value_135)
                        if value_135.tag != 32:
                            raise PortableFault(1, None)
                        value_136 = value_135.cells[2].get()
                        value_137 = not (value_136)
                        value_134 = value_137
                    value_131 = value_134
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l2527_17ad3f677e_113.get()
                        _stmt_stack[-1].append(value_138)
                        if value_138.tag != 32:
                            raise PortableFault(1, None)
                        value_139 = value_138.cells[0].get()
                        value_140 = "t2p: " + value_139
                        value_141 = value_140 + " own-key enumeration is not translated yet"
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_142)
                        _stmt_stack[-1].append(value_143)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l2520_16dbdfcc6a_6.get()
                        _roots.operands[0].append(value_144)
                        return value_144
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
                value_145 = local_t2p_l2527_17ad3f677e_113.get()
                _stmt_stack[-1].append(value_145)
                value_147 = _storage._read_tag_798546d244897c(value_145, _stmt_stack[-1])
                value_148 = value_147 == 16
                if value_148:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_149 = local_t2p_l2527_17ad3f677e_113.get()
                            _stmt_stack[-1].append(value_149)
                            if value_149.tag != 16:
                                raise PortableFault(1, None)
                            value_150 = value_149.cells[3].get()
                            _stmt_stack[-1].append(value_150)
                            value_151 = local_t2p_l2518_949e473cf3_1.get()
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_152 = value_150.invoke(value_151)
                            _stmt_stack[-1].append(value_152)
                            local_t2p_l2528_f74761ad30_152 = _roots.bind(_Cell(value_152))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_154 = _Vector([], 0)
                                    local_t2p_l2529_a37789ac0e_154 = _roots.bind(_Cell(value_154))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_156 = _roots.keep(local_t2p_l2529_a37789ac0e_154)
                                value_157 = value_156
                            local_t2p_l2530_56ff12cf1a_157 = _roots.bind(_Cell(value_157))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_159 = _Vector([], 0)
                                    local_t2p_l2531_6034daefbf_159 = _roots.bind(_Cell(value_159))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_161 = _roots.keep(local_t2p_l2531_6034daefbf_159)
                                value_162 = value_161
                            local_t2p_l2532_1399c4c736_162 = _roots.bind(_Cell(value_162))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2533_5b7605ef2d_163 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_165 = local_t2p_l2533_5b7605ef2d_163
                                        value_166 = local_t2p_l2528_f74761ad30_152.get()
                                        if value_166 is None:
                                            raise PortableFault(1, None)
                                        value_167 = value_166.get()
                                        value_168 = len(value_167.cells)
                                        value_169 = int(value_168) & ((1 << 64) - 1)
                                        value_170 = float(value_169)
                                        value_171 = value_165 < value_170
                                        value_172 = value_171
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_172:
                                        break
                                    try:
                                        def value_173():
                                            nonlocal local_t2p_l2533_5b7605ef2d_163
                                            _stmt_stack.append([])
                                            try:
                                                value_174 = local_t2p_l2528_f74761ad30_152.get()
                                                _stmt_stack[-1].append(value_174)
                                                if value_174 is None:
                                                    raise PortableFault(1, None)
                                                value_175 = value_174.get()
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = local_t2p_l2533_5b7605ef2d_163
                                                value_177 = value_176
                                                if math.isnan(value_177):
                                                    value_177 = 0
                                                elif math.isinf(value_177):
                                                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                                else:
                                                    value_177 = int(value_177)
                                                value_178 = int(value_177) & ((1 << 64) - 1)
                                                if value_178 < 0 or value_178 >= len(value_175.cells):
                                                    raise PortableFault(1, None)
                                                value_179 = value_175.cells[value_178].get()
                                                value_180 = _Cell(value_179)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_180)
                                                local_t2p_l2534_59802df045_181 = value_181
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_183 = local_t2p_l2534_59802df045_181
                                                value_184 = value_183 >= 0.0
                                                if value_184:
                                                    try:
                                                        value_185 = local_t2p_l2532_1399c4c736_162.get()
                                                        if value_185 is None:
                                                            raise PortableFault(1, None)
                                                        value_186 = value_185.get()
                                                        value_187 = len(value_186.cells)
                                                        value_188 = int(value_187) & ((1 << 64) - 1)
                                                        value_189 = float(value_188)
                                                        local_t2p_l2535_f6d4c1648e_189 = value_189
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_191 = local_t2p_l2535_f6d4c1648e_189
                                                                value_192 = value_191 > 0.0
                                                                value_193 = value_192
                                                                if value_192:
                                                                    value_194 = local_t2p_l2532_1399c4c736_162.get()
                                                                    if value_194 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_195 = value_194.get()
                                                                    value_196 = local_t2p_l2535_f6d4c1648e_189
                                                                    value_197 = value_196 - 1.0
                                                                    value_198 = value_197
                                                                    if math.isnan(value_198):
                                                                        value_198 = 0
                                                                    elif math.isinf(value_198):
                                                                        value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                                                    else:
                                                                        value_198 = int(value_198)
                                                                    value_199 = int(value_198) & ((1 << 64) - 1)
                                                                    if value_199 < 0 or value_199 >= len(value_195.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_200 = value_195.cells[value_199].get()
                                                                    value_201 = local_t2p_l2534_59802df045_181
                                                                    value_202 = value_200 > value_201
                                                                    value_193 = value_202
                                                                value_203 = value_193
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_203:
                                                                break
                                                            try:
                                                                try:
                                                                    value_204 = local_t2p_l2535_f6d4c1648e_189
                                                                    value_205 = value_204 - 1.0
                                                                    local_t2p_l2535_f6d4c1648e_189 = value_205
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
                                                        value_206 = local_t2p_l2530_56ff12cf1a_157.get()
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = local_t2p_l2532_1399c4c736_162.get()
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = _Cell(value_208)
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = local_t2p_l2535_f6d4c1648e_189
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l2528_f74761ad30_152.get()
                                                        _stmt_stack[-1].append(value_212)
                                                        if value_212 is None:
                                                            raise PortableFault(1, None)
                                                        value_213 = value_212.get()
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = local_t2p_l2533_5b7605ef2d_163
                                                        value_215 = value_214
                                                        if math.isnan(value_215):
                                                            value_215 = 0
                                                        elif math.isinf(value_215):
                                                            value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                                        else:
                                                            value_215 = int(value_215)
                                                        value_216 = int(value_215) & ((1 << 64) - 1)
                                                        if value_216 < 0 or value_216 >= len(value_213.cells):
                                                            raise PortableFault(1, None)
                                                        value_217 = value_213.cells[value_216].get()
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = local_t2p_l2534_59802df045_181
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_233953____a450ea2b60(state, value_207, value_209, value_211, value_218, value_220)
                                                else:
                                                    pass
                                        value_173()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_222():
                                            nonlocal local_t2p_l2533_5b7605ef2d_163
                                            try:
                                                value_223 = local_t2p_l2533_5b7605ef2d_163
                                                value_224 = value_223 + 1.0
                                                local_t2p_l2533_5b7605ef2d_163 = value_224
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_222()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2536_8bc1e3e160_224 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_226 = local_t2p_l2536_8bc1e3e160_224
                                        value_227 = local_t2p_l2530_56ff12cf1a_157.get()
                                        if value_227 is None:
                                            raise PortableFault(1, None)
                                        value_228 = value_227.get()
                                        value_229 = len(value_228.cells)
                                        value_230 = int(value_229) & ((1 << 64) - 1)
                                        value_231 = float(value_230)
                                        value_232 = value_226 < value_231
                                        value_233 = value_232
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_233:
                                        break
                                    try:
                                        def value_234():
                                            nonlocal local_t2p_l2536_8bc1e3e160_224
                                            with _roots.heap.statement_context:
                                                value_235 = local_t2p_l2520_16dbdfcc6a_6.get()
                                                _stmt_stack[-1].append(value_235)
                                                if value_235 is None:
                                                    raise PortableFault(1, None)
                                                value_236 = value_235.get()
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = local_t2p_l2530_56ff12cf1a_157.get()
                                                _stmt_stack[-1].append(value_237)
                                                if value_237 is None:
                                                    raise PortableFault(1, None)
                                                value_238 = value_237.get()
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = local_t2p_l2536_8bc1e3e160_224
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
                                                value_243 = value_236.capacity
                                                try:
                                                    value_236.cells.append(_Cell(value_242))
                                                    value_244 = len(value_236.cells)
                                                    value_236.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
                                                    if value_236.capacity != value_243:
                                                        value_236.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_234()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_245():
                                            nonlocal local_t2p_l2536_8bc1e3e160_224
                                            try:
                                                value_246 = local_t2p_l2536_8bc1e3e160_224
                                                value_247 = value_246 + 1.0
                                                local_t2p_l2536_8bc1e3e160_224 = value_247
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_245()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2537_b88b4154ab_247 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_249 = local_t2p_l2537_b88b4154ab_247
                                        value_250 = local_t2p_l2528_f74761ad30_152.get()
                                        if value_250 is None:
                                            raise PortableFault(1, None)
                                        value_251 = value_250.get()
                                        value_252 = len(value_251.cells)
                                        value_253 = int(value_252) & ((1 << 64) - 1)
                                        value_254 = float(value_253)
                                        value_255 = value_249 < value_254
                                        value_256 = value_255
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_256:
                                        break
                                    try:
                                        def value_257():
                                            nonlocal local_t2p_l2537_b88b4154ab_247
                                            with _roots.heap.statement_context:
                                                value_258 = local_t2p_l2528_f74761ad30_152.get()
                                                _stmt_stack[-1].append(value_258)
                                                if value_258 is None:
                                                    raise PortableFault(1, None)
                                                value_259 = value_258.get()
                                                _stmt_stack[-1].append(value_259)
                                                value_260 = local_t2p_l2537_b88b4154ab_247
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
                                                value_264 = _Cell(value_263)
                                                _stmt_stack[-1].append(value_264)
                                                value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_264)
                                                value_266 = value_265 < 0.0
                                                if value_266:
                                                    with _roots.heap.statement_context:
                                                        value_267 = local_t2p_l2520_16dbdfcc6a_6.get()
                                                        _stmt_stack[-1].append(value_267)
                                                        if value_267 is None:
                                                            raise PortableFault(1, None)
                                                        value_268 = value_267.get()
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = local_t2p_l2528_f74761ad30_152.get()
                                                        _stmt_stack[-1].append(value_269)
                                                        if value_269 is None:
                                                            raise PortableFault(1, None)
                                                        value_270 = value_269.get()
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = local_t2p_l2537_b88b4154ab_247
                                                        value_272 = value_271
                                                        if math.isnan(value_272):
                                                            value_272 = 0
                                                        elif math.isinf(value_272):
                                                            value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                                                        else:
                                                            value_272 = int(value_272)
                                                        value_273 = int(value_272) & ((1 << 64) - 1)
                                                        if value_273 < 0 or value_273 >= len(value_270.cells):
                                                            raise PortableFault(1, None)
                                                        value_274 = value_270.cells[value_273].get()
                                                        value_275 = value_268.capacity
                                                        try:
                                                            value_268.cells.append(_Cell(value_274))
                                                            value_276 = len(value_268.cells)
                                                            value_268.capacity = value_275 if value_276 <= value_275 else max(value_276, max(1, value_275 * 2))
                                                            if value_268.capacity != value_275:
                                                                value_268.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_257()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_277():
                                            nonlocal local_t2p_l2537_b88b4154ab_247
                                            try:
                                                value_278 = local_t2p_l2537_b88b4154ab_247
                                                value_279 = value_278 + 1.0
                                                local_t2p_l2537_b88b4154ab_247 = value_279
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_277()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_280 = local_t2p_l2520_16dbdfcc6a_6.get()
                            _roots.operands[0].append(value_280)
                            return value_280
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                value_281 = local_t2p_l2527_17ad3f677e_113.get()
                _stmt_stack[-1].append(value_281)
                value_283 = _storage._read_tag_798546d244897c(value_281, _stmt_stack[-1])
                value_284 = value_283 == 30
                if value_284:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_285 = _Vector([], 0)
                                    local_t2p_l2538_280bc3d4f9_285 = _roots.bind(_Cell(value_285))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_287 = _roots.keep(local_t2p_l2538_280bc3d4f9_285)
                                value_288 = value_287
                            local_t2p_l2539_daa7cef0fa_288 = _roots.bind(_Cell(value_288))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_290 = _Vector([], 0)
                                    local_t2p_l2540_b2f77fab54_290 = _roots.bind(_Cell(value_290))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_292 = _roots.keep(local_t2p_l2540_b2f77fab54_290)
                                value_293 = value_292
                            local_t2p_l2541_83c3150047_293 = _roots.bind(_Cell(value_293))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2542_315eb7567c_294 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_296 = local_t2p_l2542_315eb7567c_294
                                        value_297 = local_t2p_l2527_17ad3f677e_113.get()
                                        if value_297.tag != 30:
                                            raise PortableFault(1, None)
                                        value_298 = value_297.cells[0].get()
                                        if value_298 is None:
                                            raise PortableFault(1, None)
                                        value_299 = value_298.get()
                                        value_300 = len(value_299.cells)
                                        value_301 = int(value_300) & ((1 << 64) - 1)
                                        value_302 = float(value_301)
                                        value_303 = value_296 < value_302
                                        value_304 = value_303
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_304:
                                        break
                                    try:
                                        def value_305():
                                            nonlocal local_t2p_l2542_315eb7567c_294
                                            try:
                                                value_306 = local_t2p_l2527_17ad3f677e_113.get()
                                                if value_306.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_307 = value_306.cells[0].get()
                                                if value_307 is None:
                                                    raise PortableFault(1, None)
                                                value_308 = value_307.get()
                                                value_309 = local_t2p_l2542_315eb7567c_294
                                                value_310 = value_309
                                                if math.isnan(value_310):
                                                    value_310 = 0
                                                elif math.isinf(value_310):
                                                    value_310 = ((1 << 64) - 1) if value_310 > 0 else 0
                                                else:
                                                    value_310 = int(value_310)
                                                value_311 = int(value_310) & ((1 << 64) - 1)
                                                if value_311 < 0 or value_311 >= len(value_308.cells):
                                                    raise PortableFault(1, None)
                                                value_312 = value_308.cells[value_311].get()
                                                if value_312 is None:
                                                    raise PortableFault(1, None)
                                                value_313 = value_312.get()
                                                value_314 = (value_313._fields[0].get() if value_313._addressed & (1 << 0) else value_313._fields[0])
                                                local_t2p_l2543_a58e259603_314 = value_314
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_316 = local_t2p_l2543_a58e259603_314
                                                value_317 = _Cell(value_316)
                                                _stmt_stack[-1].append(value_317)
                                                value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_317)
                                                local_t2p_l2544_88d7b321d3_318 = value_318
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_320 = local_t2p_l2544_88d7b321d3_318
                                                value_321 = value_320 >= 0.0
                                                if value_321:
                                                    try:
                                                        value_322 = local_t2p_l2541_83c3150047_293.get()
                                                        if value_322 is None:
                                                            raise PortableFault(1, None)
                                                        value_323 = value_322.get()
                                                        value_324 = len(value_323.cells)
                                                        value_325 = int(value_324) & ((1 << 64) - 1)
                                                        value_326 = float(value_325)
                                                        local_t2p_l2545_8807af011f_326 = value_326
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_328 = local_t2p_l2545_8807af011f_326
                                                                value_329 = value_328 > 0.0
                                                                value_330 = value_329
                                                                if value_329:
                                                                    value_331 = local_t2p_l2541_83c3150047_293.get()
                                                                    if value_331 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_332 = value_331.get()
                                                                    value_333 = local_t2p_l2545_8807af011f_326
                                                                    value_334 = value_333 - 1.0
                                                                    value_335 = value_334
                                                                    if math.isnan(value_335):
                                                                        value_335 = 0
                                                                    elif math.isinf(value_335):
                                                                        value_335 = ((1 << 64) - 1) if value_335 > 0 else 0
                                                                    else:
                                                                        value_335 = int(value_335)
                                                                    value_336 = int(value_335) & ((1 << 64) - 1)
                                                                    if value_336 < 0 or value_336 >= len(value_332.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_337 = value_332.cells[value_336].get()
                                                                    value_338 = local_t2p_l2544_88d7b321d3_318
                                                                    value_339 = value_337 > value_338
                                                                    value_330 = value_339
                                                                value_340 = value_330
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_340:
                                                                break
                                                            try:
                                                                try:
                                                                    value_341 = local_t2p_l2545_8807af011f_326
                                                                    value_342 = value_341 - 1.0
                                                                    local_t2p_l2545_8807af011f_326 = value_342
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
                                                        value_343 = local_t2p_l2539_daa7cef0fa_288.get()
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = _Cell(value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = local_t2p_l2541_83c3150047_293.get()
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = local_t2p_l2545_8807af011f_326
                                                        value_348 = _Cell(value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = local_t2p_l2543_a58e259603_314
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = local_t2p_l2544_88d7b321d3_318
                                                        value_352 = _Cell(value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_233953____a450ea2b60(state, value_344, value_346, value_348, value_350, value_352)
                                                else:
                                                    pass
                                        value_305()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_354():
                                            nonlocal local_t2p_l2542_315eb7567c_294
                                            try:
                                                value_355 = local_t2p_l2542_315eb7567c_294
                                                value_356 = value_355 + 1.0
                                                local_t2p_l2542_315eb7567c_294 = value_356
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_354()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2546_dce6c42f17_356 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_358 = local_t2p_l2546_dce6c42f17_356
                                        value_359 = local_t2p_l2539_daa7cef0fa_288.get()
                                        if value_359 is None:
                                            raise PortableFault(1, None)
                                        value_360 = value_359.get()
                                        value_361 = len(value_360.cells)
                                        value_362 = int(value_361) & ((1 << 64) - 1)
                                        value_363 = float(value_362)
                                        value_364 = value_358 < value_363
                                        value_365 = value_364
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_365:
                                        break
                                    try:
                                        def value_366():
                                            nonlocal local_t2p_l2546_dce6c42f17_356
                                            with _roots.heap.statement_context:
                                                value_367 = local_t2p_l2520_16dbdfcc6a_6.get()
                                                _stmt_stack[-1].append(value_367)
                                                if value_367 is None:
                                                    raise PortableFault(1, None)
                                                value_368 = value_367.get()
                                                _stmt_stack[-1].append(value_368)
                                                value_369 = local_t2p_l2539_daa7cef0fa_288.get()
                                                _stmt_stack[-1].append(value_369)
                                                if value_369 is None:
                                                    raise PortableFault(1, None)
                                                value_370 = value_369.get()
                                                _stmt_stack[-1].append(value_370)
                                                value_371 = local_t2p_l2546_dce6c42f17_356
                                                value_372 = value_371
                                                if math.isnan(value_372):
                                                    value_372 = 0
                                                elif math.isinf(value_372):
                                                    value_372 = ((1 << 64) - 1) if value_372 > 0 else 0
                                                else:
                                                    value_372 = int(value_372)
                                                value_373 = int(value_372) & ((1 << 64) - 1)
                                                if value_373 < 0 or value_373 >= len(value_370.cells):
                                                    raise PortableFault(1, None)
                                                value_374 = value_370.cells[value_373].get()
                                                value_375 = value_368.capacity
                                                try:
                                                    value_368.cells.append(_Cell(value_374))
                                                    value_376 = len(value_368.cells)
                                                    value_368.capacity = value_375 if value_376 <= value_375 else max(value_376, max(1, value_375 * 2))
                                                    if value_368.capacity != value_375:
                                                        value_368.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_366()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_377():
                                            nonlocal local_t2p_l2546_dce6c42f17_356
                                            try:
                                                value_378 = local_t2p_l2546_dce6c42f17_356
                                                value_379 = value_378 + 1.0
                                                local_t2p_l2546_dce6c42f17_356 = value_379
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_377()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2547_3033cc2a87_379 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_381 = local_t2p_l2547_3033cc2a87_379
                                        value_382 = local_t2p_l2527_17ad3f677e_113.get()
                                        if value_382.tag != 30:
                                            raise PortableFault(1, None)
                                        value_383 = value_382.cells[0].get()
                                        if value_383 is None:
                                            raise PortableFault(1, None)
                                        value_384 = value_383.get()
                                        value_385 = len(value_384.cells)
                                        value_386 = int(value_385) & ((1 << 64) - 1)
                                        value_387 = float(value_386)
                                        value_388 = value_381 < value_387
                                        value_389 = value_388
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_389:
                                        break
                                    try:
                                        def value_390():
                                            nonlocal local_t2p_l2547_3033cc2a87_379
                                            try:
                                                value_391 = local_t2p_l2527_17ad3f677e_113.get()
                                                if value_391.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_392 = value_391.cells[0].get()
                                                if value_392 is None:
                                                    raise PortableFault(1, None)
                                                value_393 = value_392.get()
                                                value_394 = local_t2p_l2547_3033cc2a87_379
                                                value_395 = value_394
                                                if math.isnan(value_395):
                                                    value_395 = 0
                                                elif math.isinf(value_395):
                                                    value_395 = ((1 << 64) - 1) if value_395 > 0 else 0
                                                else:
                                                    value_395 = int(value_395)
                                                value_396 = int(value_395) & ((1 << 64) - 1)
                                                if value_396 < 0 or value_396 >= len(value_393.cells):
                                                    raise PortableFault(1, None)
                                                value_397 = value_393.cells[value_396].get()
                                                if value_397 is None:
                                                    raise PortableFault(1, None)
                                                value_398 = value_397.get()
                                                value_399 = (value_398._fields[0].get() if value_398._addressed & (1 << 0) else value_398._fields[0])
                                                local_t2p_l2548_f7114f6555_399 = value_399
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_401 = local_t2p_l2548_f7114f6555_399
                                                value_402 = _Cell(value_401)
                                                _stmt_stack[-1].append(value_402)
                                                value_403 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_402)
                                                value_404 = value_403 < 0.0
                                                if value_404:
                                                    with _roots.heap.statement_context:
                                                        value_405 = local_t2p_l2520_16dbdfcc6a_6.get()
                                                        _stmt_stack[-1].append(value_405)
                                                        if value_405 is None:
                                                            raise PortableFault(1, None)
                                                        value_406 = value_405.get()
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = local_t2p_l2548_f7114f6555_399
                                                        value_408 = value_406.capacity
                                                        try:
                                                            value_406.cells.append(_Cell(value_407))
                                                            value_409 = len(value_406.cells)
                                                            value_406.capacity = value_408 if value_409 <= value_408 else max(value_409, max(1, value_408 * 2))
                                                            if value_406.capacity != value_408:
                                                                value_406.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_390()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_410():
                                            nonlocal local_t2p_l2547_3033cc2a87_379
                                            try:
                                                value_411 = local_t2p_l2547_3033cc2a87_379
                                                value_412 = value_411 + 1.0
                                                local_t2p_l2547_3033cc2a87_379 = value_412
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_410()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_413 = local_t2p_l2520_16dbdfcc6a_6.get()
                            _roots.operands[0].append(value_413)
                            return value_413
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_414 = _Vector([], 0)
                        local_t2p_l2549_8e839331d5_414 = _roots.bind(_Cell(value_414))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_416 = _roots.keep(local_t2p_l2549_8e839331d5_414)
                    value_417 = value_416
                local_t2p_l2550_631005aba6_417 = _roots.bind(_Cell(value_417))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_419 = _Vector([], 0)
                        local_t2p_l2551_8c75d7a2aa_419 = _roots.bind(_Cell(value_419))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_421 = _roots.keep(local_t2p_l2551_8c75d7a2aa_419)
                    value_422 = value_421
                local_t2p_l2552_532de5ce98_422 = _roots.bind(_Cell(value_422))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_424 = _Vector([], 0)
                        local_t2p_l2553_eb9a87f8f5_424 = _roots.bind(_Cell(value_424))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_426 = _roots.keep(local_t2p_l2553_eb9a87f8f5_424)
                    value_427 = value_426
                local_t2p_l2554_6908a723ec_427 = _roots.bind(_Cell(value_427))
            except (_Return, _Thrown) as _stmt_error:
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
                value_429 = local_t2p_l2527_17ad3f677e_113.get()
                _stmt_stack[-1].append(value_429)
                value_431 = _storage._read_tag_798546d244897c(value_429, _stmt_stack[-1])
                value_432 = value_431 == 3
                if value_432:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l2555_01ba3e12d7_432 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_434 = local_t2p_l2555_01ba3e12d7_432
                                    value_435 = local_t2p_l2527_17ad3f677e_113.get()
                                    if value_435.tag != 3:
                                        raise PortableFault(1, None)
                                    value_436 = value_435.cells[0].get()
                                    if value_436 is None:
                                        raise PortableFault(1, None)
                                    value_437 = value_436.get()
                                    value_438 = len(value_437.cells)
                                    value_439 = int(value_438) & ((1 << 64) - 1)
                                    value_440 = float(value_439)
                                    value_441 = value_434 < value_440
                                    value_442 = value_441
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_442:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_443 = local_t2p_l2527_17ad3f677e_113.get()
                                        _stmt_stack[-1].append(value_443)
                                        if value_443.tag != 3:
                                            raise PortableFault(1, None)
                                        value_444 = value_443.cells[1].get()
                                        _stmt_stack[-1].append(value_444)
                                        if value_444 is None:
                                            raise PortableFault(1, None)
                                        value_445 = value_444.get()
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = local_t2p_l2555_01ba3e12d7_432
                                        value_447 = value_446
                                        if math.isnan(value_447):
                                            value_447 = 0
                                        elif math.isinf(value_447):
                                            value_447 = ((1 << 64) - 1) if value_447 > 0 else 0
                                        else:
                                            value_447 = int(value_447)
                                        value_448 = int(value_447) & ((1 << 64) - 1)
                                        if value_448 < 0 or value_448 >= len(value_445.cells):
                                            raise PortableFault(1, None)
                                        value_449 = value_445.cells[value_448].get()
                                        if value_449:
                                            def value_450():
                                                nonlocal local_t2p_l2555_01ba3e12d7_432
                                                with _roots.heap.statement_context:
                                                    value_451 = local_t2p_l2550_631005aba6_417.get()
                                                    _stmt_stack[-1].append(value_451)
                                                    if value_451 is None:
                                                        raise PortableFault(1, None)
                                                    value_452 = value_451.get()
                                                    _stmt_stack[-1].append(value_452)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_453 = local_t2p_l2555_01ba3e12d7_432
                                                            local_t2p_l2556_2afbeb431a_453 = value_453
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_455 = local_t2p_l2556_2afbeb431a_453
                                                        value_456 = value_455 == 0.0
                                                        if value_456:
                                                            value_457 = "0"
                                                        else:
                                                            value_458 = local_t2p_l2556_2afbeb431a_453
                                                            value_459 = _roots.keep(_t2p_float_text(value_458, 64, "Decimal"))
                                                            value_457 = value_459
                                                        value_460 = _roots.keep(value_457)
                                                    value_461 = "" + value_460
                                                    value_462 = value_461 + ""
                                                    value_463 = value_452.capacity
                                                    try:
                                                        value_452.cells.append(_Cell(value_462))
                                                        value_464 = len(value_452.cells)
                                                        value_452.capacity = value_463 if value_464 <= value_463 else max(value_464, max(1, value_463 * 2))
                                                        if value_452.capacity != value_463:
                                                            value_452.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_465 = local_t2p_l2554_6908a723ec_427.get()
                                                    _stmt_stack[-1].append(value_465)
                                                    if value_465 is None:
                                                        raise PortableFault(1, None)
                                                    value_466 = value_465.get()
                                                    _stmt_stack[-1].append(value_466)
                                                    value_467 = local_t2p_l2555_01ba3e12d7_432
                                                    value_468 = value_466.capacity
                                                    try:
                                                        value_466.cells.append(_Cell(value_467))
                                                        value_469 = len(value_466.cells)
                                                        value_466.capacity = value_468 if value_469 <= value_468 else max(value_469, max(1, value_468 * 2))
                                                        if value_466.capacity != value_468:
                                                            value_466.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_450()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_470 = local_t2p_l2555_01ba3e12d7_432
                                        value_471 = value_470 + 1.0
                                        local_t2p_l2555_01ba3e12d7_432 = value_471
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2557_445ce459ce_471 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_473 = local_t2p_l2557_445ce459ce_471
                            value_474 = local_t2p_l2526_f13d5c309f_108
                            if value_474 is None:
                                raise PortableFault(1, None)
                            value_475 = value_474.get()
                            value_476 = (value_475._fields[3].get() if value_475._addressed & (1 << 3) else value_475._fields[3])
                            if value_476 is None:
                                raise PortableFault(1, None)
                            value_477 = value_476.get()
                            value_478 = len(value_477.cells)
                            value_479 = int(value_478) & ((1 << 64) - 1)
                            value_480 = float(value_479)
                            value_481 = value_473 < value_480
                            value_482 = value_481
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_482:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_483 = local_t2p_l2526_f13d5c309f_108
                                    if value_483 is None:
                                        raise PortableFault(1, None)
                                    value_484 = value_483.get()
                                    value_485 = (value_484._fields[3].get() if value_484._addressed & (1 << 3) else value_484._fields[3])
                                    if value_485 is None:
                                        raise PortableFault(1, None)
                                    value_486 = value_485.get()
                                    value_487 = local_t2p_l2557_445ce459ce_471
                                    value_488 = value_487
                                    if math.isnan(value_488):
                                        value_488 = 0
                                    elif math.isinf(value_488):
                                        value_488 = ((1 << 64) - 1) if value_488 > 0 else 0
                                    else:
                                        value_488 = int(value_488)
                                    value_489 = int(value_488) & ((1 << 64) - 1)
                                    if value_489 < 0 or value_489 >= len(value_486.cells):
                                        raise PortableFault(1, None)
                                    value_490 = value_486.cells[value_489].get()
                                    local_t2p_l2558_a8d147778b_490 = _roots.bind(_Cell(value_490))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_492 = local_t2p_l2558_a8d147778b_490.get()
                                    _stmt_stack[-1].append(value_492)
                                    if value_492 is None:
                                        raise PortableFault(1, None)
                                    value_493 = value_492.get()
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = (value_493._fields[0].get() if value_493._addressed & (1 << 0) else value_493._fields[0])
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = _storage._read_tag_37f69ecb266d05(value_494, _roots.operands[-1])
                                    value_496 = value_495 == 4
                                    value_497 = value_496
                                    if value_496:
                                        value_498 = local_t2p_l2558_a8d147778b_490.get()
                                        _stmt_stack[-1].append(value_498)
                                        if value_498 is None:
                                            raise PortableFault(1, None)
                                        value_499 = value_498.get()
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = (value_499._fields[5].get() if value_499._addressed & (1 << 5) else value_499._fields[5])
                                        value_501 = value_500
                                        if not value_500:
                                            value_502 = local_t2p_l2518_949e473cf3_1.get()
                                            value_503 = not (value_502)
                                            value_501 = value_503
                                        value_497 = value_501
                                    if value_497:
                                        def value_504():
                                            nonlocal local_t2p_l2557_445ce459ce_471
                                            _stmt_stack.append([])
                                            try:
                                                value_505 = local_t2p_l2558_a8d147778b_490.get()
                                                _stmt_stack[-1].append(value_505)
                                                if value_505 is None:
                                                    raise PortableFault(1, None)
                                                value_506 = value_505.get()
                                                _stmt_stack[-1].append(value_506)
                                                value_507 = (value_506._fields[0].get() if value_506._addressed & (1 << 0) else value_506._fields[0])
                                                _stmt_stack[-1].append(value_507)
                                                if value_507.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_508 = value_507._read(0)
                                                value_509 = _Cell(value_508)
                                                _stmt_stack[-1].append(value_509)
                                                value_510 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_509)
                                                local_t2p_l2559_02f5992d46_510 = value_510
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_512 = local_t2p_l2559_02f5992d46_510
                                                value_513 = value_512 >= 0.0
                                                value_514 = value_513
                                                if value_513:
                                                    value_515 = local_t2p_l2527_17ad3f677e_113.get()
                                                    _stmt_stack[-1].append(value_515)
                                                    value_517 = _storage._read_tag_798546d244897c(value_515, _stmt_stack[-1])
                                                    value_518 = value_517 == 3
                                                    value_519 = value_518
                                                    if value_518:
                                                        value_520 = local_t2p_l2559_02f5992d46_510
                                                        value_521 = local_t2p_l2527_17ad3f677e_113.get()
                                                        _stmt_stack[-1].append(value_521)
                                                        if value_521.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_522 = value_521.cells[0].get()
                                                        _stmt_stack[-1].append(value_522)
                                                        if value_522 is None:
                                                            raise PortableFault(1, None)
                                                        value_523 = value_522.get()
                                                        _stmt_stack[-1].append(value_523)
                                                        value_524 = len(value_523.cells)
                                                        value_525 = int(value_524) & ((1 << 64) - 1)
                                                        value_526 = float(value_525)
                                                        value_527 = value_520 < value_526
                                                        value_519 = value_527
                                                    value_528 = value_519
                                                    if value_519:
                                                        value_529 = local_t2p_l2527_17ad3f677e_113.get()
                                                        _stmt_stack[-1].append(value_529)
                                                        if value_529.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_530 = value_529.cells[1].get()
                                                        _stmt_stack[-1].append(value_530)
                                                        if value_530 is None:
                                                            raise PortableFault(1, None)
                                                        value_531 = value_530.get()
                                                        _stmt_stack[-1].append(value_531)
                                                        value_532 = local_t2p_l2559_02f5992d46_510
                                                        value_533 = value_532
                                                        if math.isnan(value_533):
                                                            value_533 = 0
                                                        elif math.isinf(value_533):
                                                            value_533 = ((1 << 64) - 1) if value_533 > 0 else 0
                                                        else:
                                                            value_533 = int(value_533)
                                                        value_534 = int(value_533) & ((1 << 64) - 1)
                                                        if value_534 < 0 or value_534 >= len(value_531.cells):
                                                            raise PortableFault(1, None)
                                                        value_535 = value_531.cells[value_534].get()
                                                        value_528 = value_535
                                                    value_536 = not (value_528)
                                                    value_514 = value_536
                                                if value_514:
                                                    try:
                                                        value_537 = local_t2p_l2554_6908a723ec_427.get()
                                                        if value_537 is None:
                                                            raise PortableFault(1, None)
                                                        value_538 = value_537.get()
                                                        value_539 = len(value_538.cells)
                                                        value_540 = int(value_539) & ((1 << 64) - 1)
                                                        value_541 = float(value_540)
                                                        local_t2p_l2560_5c25be2b10_541 = value_541
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_543 = local_t2p_l2560_5c25be2b10_541
                                                                value_544 = value_543 > 0.0
                                                                value_545 = value_544
                                                                if value_544:
                                                                    value_546 = local_t2p_l2554_6908a723ec_427.get()
                                                                    if value_546 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_547 = value_546.get()
                                                                    value_548 = local_t2p_l2560_5c25be2b10_541
                                                                    value_549 = value_548 - 1.0
                                                                    value_550 = value_549
                                                                    if math.isnan(value_550):
                                                                        value_550 = 0
                                                                    elif math.isinf(value_550):
                                                                        value_550 = ((1 << 64) - 1) if value_550 > 0 else 0
                                                                    else:
                                                                        value_550 = int(value_550)
                                                                    value_551 = int(value_550) & ((1 << 64) - 1)
                                                                    if value_551 < 0 or value_551 >= len(value_547.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_552 = value_547.cells[value_551].get()
                                                                    value_553 = local_t2p_l2559_02f5992d46_510
                                                                    value_554 = value_552 > value_553
                                                                    value_545 = value_554
                                                                value_555 = value_545
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_555:
                                                                break
                                                            try:
                                                                try:
                                                                    value_556 = local_t2p_l2560_5c25be2b10_541
                                                                    value_557 = value_556 - 1.0
                                                                    local_t2p_l2560_5c25be2b10_541 = value_557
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
                                                        value_558 = local_t2p_l2550_631005aba6_417.get()
                                                        _stmt_stack[-1].append(value_558)
                                                        value_559 = _Cell(value_558)
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = local_t2p_l2554_6908a723ec_427.get()
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = _Cell(value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = local_t2p_l2560_5c25be2b10_541
                                                        value_563 = _Cell(value_562)
                                                        _stmt_stack[-1].append(value_563)
                                                        value_564 = local_t2p_l2558_a8d147778b_490.get()
                                                        _stmt_stack[-1].append(value_564)
                                                        if value_564 is None:
                                                            raise PortableFault(1, None)
                                                        value_565 = value_564.get()
                                                        _stmt_stack[-1].append(value_565)
                                                        value_566 = (value_565._fields[0].get() if value_565._addressed & (1 << 0) else value_565._fields[0])
                                                        _stmt_stack[-1].append(value_566)
                                                        if value_566.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_567 = value_566._read(0)
                                                        value_568 = _Cell(value_567)
                                                        _stmt_stack[-1].append(value_568)
                                                        value_569 = local_t2p_l2559_02f5992d46_510
                                                        value_570 = _Cell(value_569)
                                                        _stmt_stack[-1].append(value_570)
                                                        value_571 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_233953____a450ea2b60(state, value_559, value_561, value_563, value_568, value_570)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_572 = local_t2p_l2559_02f5992d46_510
                                                        value_573 = value_572 < 0.0
                                                        value_574 = value_573
                                                        if value_573:
                                                            value_575 = local_t2p_l2527_17ad3f677e_113.get()
                                                            _stmt_stack[-1].append(value_575)
                                                            value_577 = _storage._read_tag_798546d244897c(value_575, _stmt_stack[-1])
                                                            value_578 = value_577 == 3
                                                            value_579 = value_578
                                                            if value_578:
                                                                value_580 = local_t2p_l2558_a8d147778b_490.get()
                                                                _stmt_stack[-1].append(value_580)
                                                                if value_580 is None:
                                                                    raise PortableFault(1, None)
                                                                value_581 = value_580.get()
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = (value_581._fields[0].get() if value_581._addressed & (1 << 0) else value_581._fields[0])
                                                                _stmt_stack[-1].append(value_582)
                                                                if value_582.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_583 = value_582._read(0)
                                                                value_584 = value_583 == "length"
                                                                value_579 = value_584
                                                            value_585 = not (value_579)
                                                            value_574 = value_585
                                                        if value_574:
                                                            with _roots.heap.statement_context:
                                                                value_586 = local_t2p_l2552_532de5ce98_422.get()
                                                                _stmt_stack[-1].append(value_586)
                                                                if value_586 is None:
                                                                    raise PortableFault(1, None)
                                                                value_587 = value_586.get()
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = local_t2p_l2558_a8d147778b_490.get()
                                                                _stmt_stack[-1].append(value_588)
                                                                if value_588 is None:
                                                                    raise PortableFault(1, None)
                                                                value_589 = value_588.get()
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = (value_589._fields[0].get() if value_589._addressed & (1 << 0) else value_589._fields[0])
                                                                _stmt_stack[-1].append(value_590)
                                                                if value_590.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_591 = value_590._read(0)
                                                                value_592 = value_587.capacity
                                                                try:
                                                                    value_587.cells.append(_Cell(value_591))
                                                                    value_593 = len(value_587.cells)
                                                                    value_587.capacity = value_592 if value_593 <= value_592 else max(value_593, max(1, value_592 * 2))
                                                                    if value_587.capacity != value_592:
                                                                        value_587.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                        value_504()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_594 = local_t2p_l2557_445ce459ce_471
                                value_595 = value_594 + 1.0
                                local_t2p_l2557_445ce459ce_471 = value_595
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2561_a57989ca00_595 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_597 = local_t2p_l2561_a57989ca00_595
                            value_598 = local_t2p_l2550_631005aba6_417.get()
                            if value_598 is None:
                                raise PortableFault(1, None)
                            value_599 = value_598.get()
                            value_600 = len(value_599.cells)
                            value_601 = int(value_600) & ((1 << 64) - 1)
                            value_602 = float(value_601)
                            value_603 = value_597 < value_602
                            value_604 = value_603
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_604:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_605 = local_t2p_l2520_16dbdfcc6a_6.get()
                                _stmt_stack[-1].append(value_605)
                                if value_605 is None:
                                    raise PortableFault(1, None)
                                value_606 = value_605.get()
                                _stmt_stack[-1].append(value_606)
                                value_607 = local_t2p_l2550_631005aba6_417.get()
                                _stmt_stack[-1].append(value_607)
                                if value_607 is None:
                                    raise PortableFault(1, None)
                                value_608 = value_607.get()
                                _stmt_stack[-1].append(value_608)
                                value_609 = local_t2p_l2561_a57989ca00_595
                                value_610 = value_609
                                if math.isnan(value_610):
                                    value_610 = 0
                                elif math.isinf(value_610):
                                    value_610 = ((1 << 64) - 1) if value_610 > 0 else 0
                                else:
                                    value_610 = int(value_610)
                                value_611 = int(value_610) & ((1 << 64) - 1)
                                if value_611 < 0 or value_611 >= len(value_608.cells):
                                    raise PortableFault(1, None)
                                value_612 = value_608.cells[value_611].get()
                                value_613 = value_606.capacity
                                try:
                                    value_606.cells.append(_Cell(value_612))
                                    value_614 = len(value_606.cells)
                                    value_606.capacity = value_613 if value_614 <= value_613 else max(value_614, max(1, value_613 * 2))
                                    if value_606.capacity != value_613:
                                        value_606.owner = object()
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
                                value_615 = local_t2p_l2561_a57989ca00_595
                                value_616 = value_615 + 1.0
                                local_t2p_l2561_a57989ca00_595 = value_616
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
                value_617 = local_t2p_l2518_949e473cf3_1.get()
                value_618 = not (value_617)
                value_619 = value_618
                if value_618:
                    value_620 = local_t2p_l2527_17ad3f677e_113.get()
                    _stmt_stack[-1].append(value_620)
                    value_622 = _storage._read_tag_798546d244897c(value_620, _stmt_stack[-1])
                    value_623 = value_622 == 3
                    value_619 = value_623
                if value_619:
                    _stmt_stack.append([])
                    try:
                        value_624 = local_t2p_l2520_16dbdfcc6a_6.get()
                        _stmt_stack[-1].append(value_624)
                        if value_624 is None:
                            raise PortableFault(1, None)
                        value_625 = value_624.get()
                        _stmt_stack[-1].append(value_625)
                        value_626 = value_625.capacity
                        try:
                            value_625.cells.append(_Cell("length"))
                            value_627 = len(value_625.cells)
                            value_625.capacity = value_626 if value_627 <= value_626 else max(value_627, max(1, value_626 * 2))
                            if value_625.capacity != value_626:
                                value_625.owner = object()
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
                    local_t2p_l2562_38437dc815_627 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_629 = local_t2p_l2562_38437dc815_627
                            value_630 = local_t2p_l2552_532de5ce98_422.get()
                            if value_630 is None:
                                raise PortableFault(1, None)
                            value_631 = value_630.get()
                            value_632 = len(value_631.cells)
                            value_633 = int(value_632) & ((1 << 64) - 1)
                            value_634 = float(value_633)
                            value_635 = value_629 < value_634
                            value_636 = value_635
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_636:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_637 = local_t2p_l2520_16dbdfcc6a_6.get()
                                _stmt_stack[-1].append(value_637)
                                if value_637 is None:
                                    raise PortableFault(1, None)
                                value_638 = value_637.get()
                                _stmt_stack[-1].append(value_638)
                                value_639 = local_t2p_l2552_532de5ce98_422.get()
                                _stmt_stack[-1].append(value_639)
                                if value_639 is None:
                                    raise PortableFault(1, None)
                                value_640 = value_639.get()
                                _stmt_stack[-1].append(value_640)
                                value_641 = local_t2p_l2562_38437dc815_627
                                value_642 = value_641
                                if math.isnan(value_642):
                                    value_642 = 0
                                elif math.isinf(value_642):
                                    value_642 = ((1 << 64) - 1) if value_642 > 0 else 0
                                else:
                                    value_642 = int(value_642)
                                value_643 = int(value_642) & ((1 << 64) - 1)
                                if value_643 < 0 or value_643 >= len(value_640.cells):
                                    raise PortableFault(1, None)
                                value_644 = value_640.cells[value_643].get()
                                value_645 = value_638.capacity
                                try:
                                    value_638.cells.append(_Cell(value_644))
                                    value_646 = len(value_638.cells)
                                    value_638.capacity = value_645 if value_646 <= value_645 else max(value_646, max(1, value_645 * 2))
                                    if value_638.capacity != value_645:
                                        value_638.owner = object()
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
                                value_647 = local_t2p_l2562_38437dc815_627
                                value_648 = value_647 + 1.0
                                local_t2p_l2562_38437dc815_627 = value_648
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
                value_649 = local_t2p_l2520_16dbdfcc6a_6.get()
                _roots.operands[0].append(value_649)
                return value_649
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

_linked_fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623 = False
def fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623(state, local_t2p_l2797_785b1071ba_0, local_t2p_l2798_e115780eee_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623"
    global _linked_fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623 = True
    with state._heap.frame(state, (local_t2p_l2797_785b1071ba_0, local_t2p_l2798_e115780eee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2798_e115780eee_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2799_5083a3a16b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2799_5083a3a16b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2799_5083a3a16b_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 0
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2799_5083a3a16b_6
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l2798_e115780eee_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2800_89ff6f3a56_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_22 = _Vector([], 0)
                        local_t2p_l2801_c641143c4d_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l2801_c641143c4d_22)
                    value_25 = value_24
                local_t2p_l2802_7dd8cf4d89_25 = value_25
                _roots.scopes[-1].append(local_t2p_l2802_7dd8cf4d89_25)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2803_0569d49b4d_26 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_28 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l2800_89ff6f3a56_20.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_32, value_33)
                            local_t2p_l2804_adede86484_34 = value_34
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_36 = local_t2p_l2804_adede86484_34
                                    value_37 = value_36 >= 0.0
                                    value_38 = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_38:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_39 = local_t2p_l2800_89ff6f3a56_20.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = local_t2p_l2804_adede86484_34
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_41, value_43)
                                            _stmt_stack[-1].append(value_44)
                                            local_t2p_l2805_e6992b8e8d_44 = _roots.bind(_Cell(value_44))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_46 = local_t2p_l2802_7dd8cf4d89_25
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = local_t2p_l2799_5083a3a16b_6
                                            value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                                            value_50 = value_49 == 0
                                            if value_50:
                                                value_52 = local_t2p_l2805_e6992b8e8d_44.get()
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                _stmt_stack[-1].append(value_53)
                                                value_51 = value_53
                                            else:
                                                value_54 = local_t2p_l2799_5083a3a16b_6
                                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = local_t2p_l2798_e115780eee_1.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(2.0)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_58, value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                def value_62():
                                                    nonlocal local_t2p_l2803_0569d49b4d_26, local_t2p_l2804_adede86484_34
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_63 = local_t2p_l2805_e6992b8e8d_44.get()
                                                            value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                            value_65 = _Cell(value_64)
                                                            value_66 = local_t2p_l2803_0569d49b4d_26
                                                            value_67 = value_66
                                                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_67,))
                                                            value_69 = _Cell(value_68)
                                                            value_70 = _Vector([value_65, value_69], 2)
                                                            local_t2p_l2806_5ddb714e46_70 = _roots.bind(_Cell(value_70))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_72 = _roots.keep(local_t2p_l2806_5ddb714e46_70)
                                                        value_73 = value_72
                                                    return value_73
                                                value_74 = _roots.keep(value_62())
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_56, value_61, value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_51 = value_76
                                            value_77 = value_47.capacity
                                            try:
                                                value_47.cells.append(_Cell(value_51))
                                                value_78 = len(value_47.cells)
                                                value_47.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                                if value_47.capacity != value_77:
                                                    value_47.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        try:
                                            value_79 = local_t2p_l2803_0569d49b4d_26
                                            value_80 = value_79 + 1.0
                                            local_t2p_l2803_0569d49b4d_26 = value_80
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_81 = local_t2p_l2800_89ff6f3a56_20.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = local_t2p_l2804_adede86484_34
                                            value_85 = value_84 + 1.0
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_83, value_86)
                                            local_t2p_l2804_adede86484_34 = value_87
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_29:
                        if value_29.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l2807_c88bc5687f_87 = _roots.bind(_Cell(value_29.value))
                                _stmt_stack.append([])
                                try:
                                    value_89 = None
                                    try:
                                        try:
                                            def value_91():
                                                nonlocal local_t2p_l2803_0569d49b4d_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_92 = local_t2p_l2800_89ff6f3a56_20.get()
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_94)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_91()
                                        except _Thrown as value_90:
                                            if value_90.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2808_bf6e59b581_95 = _roots.bind(_Cell(value_90.value))
                                            else:
                                                raise
                                    except BaseException as value_90:
                                        value_89 = value_90
                                    if not isinstance(value_89, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_89):
                                                pass
                                        except BaseException as value_90:
                                            value_89 = value_90
                                    if value_89 is not None:
                                        raise value_89
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l2807_c88bc5687f_87.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_99)
                                    _stmt_stack[-1].append(value_100)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_29:
                    value_28 = value_29
                if not isinstance(value_28, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_28):
                            pass
                    except BaseException as value_29:
                        value_28 = value_29
                if value_28 is not None:
                    raise value_28
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l2802_7dd8cf4d89_25
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_102)
                _stmt_stack[-1].append(value_103)
                raise _Return(value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4 = False
def fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4(state, local_t2p_l2822_87e959a3f5_0, local_t2p_l2823_0fa3890b04_1):
    "Generated function: fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4"
    global _linked_fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4, unit_8bbb157562b1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4 = True
    with state._heap.frame(state, (local_t2p_l2822_87e959a3f5_0, local_t2p_l2823_0fa3890b04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2823_0fa3890b04_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_jsAdd_263966____425502e858 = False
def fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, local_t2p_l2830_06e9b8a91d_0, local_t2p_l2831_ff698e289d_1):
    "Generated function: fn_t2p_rt_core_ts_jsAdd_263966____425502e858"
    global _linked_fn_t2p_rt_core_ts_jsAdd_263966____425502e858, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsAdd_263966____425502e858:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsAdd_263966____425502e858 = True
    with state._heap.frame(state, (local_t2p_l2830_06e9b8a91d_0, local_t2p_l2831_ff698e289d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2830_06e9b8a91d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("default")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2832_bc805943a5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2832_bc805943a5_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2831_ff698e289d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("default")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2833_48273588a6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2833_48273588a6_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2832_bc805943a5_7
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 4
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l2833_48273588a6_13
                    value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                    value_21 = value_20 == 4
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l2832_bc805943a5_7
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_24)
                        value_26 = local_t2p_l2833_48273588a6_13
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_28)
                        value_30 = value_25 + value_29
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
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
                value_33 = local_t2p_l2832_bc805943a5_7
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_35)
                value_37 = local_t2p_l2833_48273588a6_13
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_39)
                value_41 = value_36 + value_40
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_42,))
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa = False
def fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa(state, local_t2p_l2910_a4bd44e68c_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa"
    global _linked_fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa = True
    with state._heap.frame(state, (local_t2p_l2910_a4bd44e68c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2910_a4bd44e68c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_4)
                local_t2p_l2911_f55669b6bb_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2911_f55669b6bb_5
                if 0.0 == 0.0:
                    value_8 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_8 = 1.0 / 0.0
                value_9 = value_7 == value_8
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l2911_f55669b6bb_5
                    value_12 = -(1.0)
                    if 0.0 == 0.0:
                        value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                    else:
                        value_13 = value_12 / 0.0
                    value_14 = value_11 == value_13
                    value_10 = value_14
                if value_10:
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
            try:
                value_15 = local_t2p_l2911_f55669b6bb_5
                if 4294967296.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 4294967296.0)
                    except ValueError:
                        value_16 = float('nan')
                local_t2p_l2912_b36d9dfdb2_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2912_b36d9dfdb2_16
                value_19 = value_18 == 0.0
                if value_19:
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
                value_20 = local_t2p_l2912_b36d9dfdb2_16
                value_21 = value_20 < 0.0
                if value_21:
                    try:
                        value_22 = local_t2p_l2912_b36d9dfdb2_16
                        value_23 = value_22 + 4294967296.0
                        local_t2p_l2912_b36d9dfdb2_16 = value_23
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
                value_24 = local_t2p_l2912_b36d9dfdb2_16
                value_25 = value_24 >= 2147483648.0
                if value_25:
                    value_27 = local_t2p_l2912_b36d9dfdb2_16
                    value_28 = value_27 - 4294967296.0
                    value_26 = value_28
                else:
                    value_29 = local_t2p_l2912_b36d9dfdb2_16
                    value_26 = value_29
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

_linked_fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119 = False
def fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119(state, local_t2p_l2946_4b03be0aed_0, local_t2p_l2947_2304b6e4e7_1):
    "Generated function: fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119"
    global _linked_fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119 = True
    with state._heap.frame(state, (local_t2p_l2946_4b03be0aed_0, local_t2p_l2947_2304b6e4e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                if 0.0 == 0.0:
                    value_3 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_3 = 1.0 / 0.0
                local_t2p_l2948_3345584bce_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2949_a4d4249d01_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2950_36737c0ead_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l2950_36737c0ead_5
                            value_8 = local_t2p_l2947_2304b6e4e7_1.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l2947_2304b6e4e7_1.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l2950_36737c0ead_5
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_22)
                                local_t2p_l2951_7890f05d04_23 = value_23
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l2951_7890f05d04_23
                                value_26 = local_t2p_l2951_7890f05d04_23
                                value_27 = value_25 != value_26
                                if value_27:
                                    try:
                                        local_t2p_l2949_a4d4249d01_4 = True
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
                                value_28 = local_t2p_l2951_7890f05d04_23
                                value_29 = local_t2p_l2948_3345584bce_3
                                value_30 = value_28 < value_29
                                value_31 = value_30
                                if not value_30:
                                    value_32 = local_t2p_l2951_7890f05d04_23
                                    value_33 = value_32 == 0.0
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l2948_3345584bce_3
                                        value_36 = value_35 == 0.0
                                        value_34 = value_36
                                    value_37 = value_34
                                    if value_34:
                                        value_38 = local_t2p_l2951_7890f05d04_23
                                        if value_38 == 0.0:
                                            value_39 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_38))
                                        else:
                                            value_39 = 1.0 / value_38
                                        value_40 = value_39 < 0.0
                                        value_37 = value_40
                                    value_31 = value_37
                                if value_31:
                                    try:
                                        value_41 = local_t2p_l2951_7890f05d04_23
                                        local_t2p_l2948_3345584bce_3 = value_41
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
                                value_42 = local_t2p_l2950_36737c0ead_5
                                value_43 = value_42 + 1.0
                                local_t2p_l2950_36737c0ead_5 = value_43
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
                value_44 = local_t2p_l2949_a4d4249d01_4
                if value_44:
                    if 0.0 == 0.0:
                        value_46 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_46 = 0.0 / 0.0
                    value_45 = value_46
                else:
                    value_47 = local_t2p_l2948_3345584bce_3
                    value_45 = value_47
                value_48 = value_45
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_48,))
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

_linked_fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46 = False
def fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46(state, local_t2p_l2956_fec476a979_0, local_t2p_l2957_432cc1fd51_1):
    "Generated function: fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46"
    global _linked_fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46 = True
    with state._heap.frame(state, (local_t2p_l2956_fec476a979_0, local_t2p_l2957_432cc1fd51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Math.log needs its shared numeric operation")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c = False
def fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c(state, local_t2p_l3073_c6859974d5_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c"
    global _linked_fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c = True
    with state._heap.frame(state, (local_t2p_l3073_c6859974d5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l3073_c6859974d5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_3.capacity
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = len(value_3.cells)
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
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

_linked_fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16 = False
def fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16"
    global _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49.get()
                if value_1:
                    _stmt_stack.append([])
                    try:
                        value_2 = state.global_t2p_rt_core_ts_realmHostRelease_289148___f57757387d.get()
                        _stmt_stack[-1].append(value_2)
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.invoke()
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_t2p_static_fn_1563____a941080030(state, local_t2p_l3085_63f9d12ae0_0):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_1563____a941080030"
    with state._heap.frame(state, (local_t2p_l3085_63f9d12ae0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3085_63f9d12ae0_0.get()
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

_linked_fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3 = False
def fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3(state):
    "Generated function: fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3"
    global _linked_fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClassCache_12229___ini_dd990ea8d3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62 = False
def fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62(state):
    "Generated function: fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62"
    global _linked_fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_nextSymbolHash_13654___in_8e6fc1e872(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_nextSymbolHash_13654___in_8e6fc1e872"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575 = False
def fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d = False
def fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_185067____336daf7a48(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6 = False
def fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_185105____580edaf4c8(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e = False
def fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_185390____b20b2c6e79(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f = False
def fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374 = False
def fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_187122_done___ini_e89c36f374 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d = False
def fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_188666____13d431fb5d(state)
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

_linked_fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a = False
def fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a"
    global _linked_fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_emptyRealmHostRun_289263__08d5c6ec20(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_emptyRealmHostRun_289263__08d5c6ec20, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_emptyRealmHostRun_289263__08d5c6ec20), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67 = False
def fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_293200____45aae79528(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_parseIntCache_12608___ini_7897a58b10(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_iteratorPrototype_55699___b8b9a60edc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_realmEntryChecks_288944___85b80fb9a3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6(state)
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
