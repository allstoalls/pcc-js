# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d = False
def fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(7).value = "RegExp String Iterator"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e = False
def fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, local_t2p_l7284_54bf158d98_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e"
    global _linked_fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e = True
    with state._heap.frame(state, (local_t2p_l7284_54bf158d98_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7284_54bf158d98_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_3)
                if value_4:
                    try:
                        value_5 = local_t2p_l7284_54bf158d98_0.get()
                        value_6 = value_5 - 48.0
                        return value_6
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
                value_7 = local_t2p_l7284_54bf158d98_0.get()
                value_8 = value_7 >= 97.0
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l7284_54bf158d98_0.get()
                    value_11 = value_10 <= 102.0
                    value_9 = value_11
                if value_9:
                    try:
                        value_12 = local_t2p_l7284_54bf158d98_0.get()
                        value_13 = value_12 - 97.0
                        value_14 = value_13 + 10.0
                        return value_14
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
                value_15 = local_t2p_l7284_54bf158d98_0.get()
                value_16 = value_15 - 65.0
                value_17 = value_16 + 10.0
                return value_17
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

_linked_fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8 = False
def fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8(state, local_t2p_l7322_2902c7e7d9_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8"
    global _linked_fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8 = True
    with state._heap.frame(state, (local_t2p_l7322_2902c7e7d9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l7323_e1fda51d66_1 = 0.0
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
                        value_3 = local_t2p_l7322_2902c7e7d9_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_4)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_6)
                        value_8 = value_7
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_8:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l7323_e1fda51d66_1
                            value_10 = value_9 * 10.0
                            value_11 = local_t2p_l7322_2902c7e7d9_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_12)
                            value_14 = value_13 - 48.0
                            value_15 = value_10 + value_14
                            local_t2p_l7323_e1fda51d66_1 = value_15
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = None
                            try:
                                value_18 = local_t2p_l7322_2902c7e7d9_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_17 = value_19
                            except PortableFault as value_20:
                                value_16 = value_20
                                value_17 = None
                            value_21 = local_t2p_l7322_2902c7e7d9_0.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                            value_24 = value_23 + 1.0
                            if value_16 is not None:
                                raise value_16
                            value_17._cell(1).value = value_24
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
                value_25 = local_t2p_l7323_e1fda51d66_1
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

_linked_fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2 = False
def fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2(state, local_t2p_l7371_78187662fd_0, local_t2p_l7372_f36578489e_1):
    "Generated function: fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2"
    global _linked_fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2, unit_73e301235121
    if not _linked_fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2 = True
    with state._heap.frame(state, (local_t2p_l7371_78187662fd_0, local_t2p_l7372_f36578489e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7372_f36578489e_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 1000000.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _stmt_stack[-1].append(value_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_11 = _Vector([], 0)
                                local_t2p_l7373_1c8260c291_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l7373_1c8260c291_11)
                            value_14 = value_13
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
                value_15 = local_t2p_l7372_f36578489e_1.get()
                _roots.operands[0].append(value_15)
                return value_15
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

def fn_t2p_rt_regexp_ts_complement_18172____e925f4707b(state, local_t2p_l7407_c885d74ebf_0, local_t2p_l7408_6e0e2ceb1a_1):
    "Generated function: fn_t2p_rt_regexp_ts_complement_18172____e925f4707b"
    with state._heap.frame(state, (local_t2p_l7407_c885d74ebf_0, local_t2p_l7408_6e0e2ceb1a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l7409_d63063a93f_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l7409_d63063a93f_3)
                    value_6 = value_5
                local_t2p_l7410_ba7263a87d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7410_ba7263a87d_6)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7411_2298fea973_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7412_ddaf004fae_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l7412_ddaf004fae_8
                            value_11 = local_t2p_l7407_c885d74ebf_0.get()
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
                                value_18 = local_t2p_l7407_c885d74ebf_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l7412_ddaf004fae_8
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                value_24 = local_t2p_l7411_2298fea973_7
                                value_25 = value_23 > value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l7410_ba7263a87d_6
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = local_t2p_l7411_2298fea973_7
                                        value_29 = value_27.capacity
                                        try:
                                            value_27.cells.append(_Cell(value_28))
                                            value_30 = len(value_27.cells)
                                            value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                            if value_27.capacity != value_29:
                                                value_27.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l7410_ba7263a87d_6
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l7407_c885d74ebf_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l7412_ddaf004fae_8
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                            raise PortableFault(1, None)
                                        value_38 = value_34.cells[value_37].get()
                                        value_39 = value_38 - 1.0
                                        value_40 = value_32.capacity
                                        try:
                                            value_32.cells.append(_Cell(value_39))
                                            value_41 = len(value_32.cells)
                                            value_32.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_32.capacity != value_40:
                                                value_32.owner = object()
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
                            try:
                                value_42 = local_t2p_l7407_c885d74ebf_0.get()
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                value_44 = local_t2p_l7412_ddaf004fae_8
                                value_45 = value_44 + 1.0
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_43.cells[value_47].get()
                                value_49 = value_48 + 1.0
                                local_t2p_l7411_2298fea973_7 = value_49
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
                                value_50 = local_t2p_l7412_ddaf004fae_8
                                value_51 = value_50 + 2.0
                                local_t2p_l7412_ddaf004fae_8 = value_51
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
                value_52 = local_t2p_l7411_2298fea973_7
                value_53 = local_t2p_l7408_6e0e2ceb1a_1.get()
                value_54 = value_52 <= value_53
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l7410_ba7263a87d_6
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l7411_2298fea973_7
                        value_58 = value_56.capacity
                        try:
                            value_56.cells.append(_Cell(value_57))
                            value_59 = len(value_56.cells)
                            value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                            if value_56.capacity != value_58:
                                value_56.owner = object()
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
                        value_60 = local_t2p_l7410_ba7263a87d_6
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l7408_6e0e2ceb1a_1.get()
                        value_63 = value_61.capacity
                        try:
                            value_61.cells.append(_Cell(value_62))
                            value_64 = len(value_61.cells)
                            value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                            if value_61.capacity != value_63:
                                value_61.owner = object()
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
                value_65 = local_t2p_l7410_ba7263a87d_6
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2 = False
def fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2, unit_4fb770ef35bb, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.replace]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873 = False
def fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56403_done___in_0dd0c98873 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_caseAliases_1990___init_e3a4fe79cd(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_55692_done___in_d5229ce4e7(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_57875_done___in_3eda0caccc(state)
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
