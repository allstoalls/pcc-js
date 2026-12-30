# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, local_t2p_l14064_12bdf43598_0, local_t2p_l14065_9f3c431469_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e"
    with state._heap.frame(state, (local_t2p_l14064_12bdf43598_0, local_t2p_l14065_9f3c431469_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14064_12bdf43598_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = local_t2p_l14065_9f3c431469_1.get()
                value_7 = value_5 + value_6
                value_8 = local_t2p_l14064_12bdf43598_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_7 < value_14
                if value_15:
                    value_17 = local_t2p_l14064_12bdf43598_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = local_t2p_l14064_12bdf43598_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = local_t2p_l14065_9f3c431469_1.get()
                    value_25 = value_23 + value_24
                    value_26 = value_25
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_28 = value_20.cells[value_27].get()
                    value_16 = value_28
                else:
                    value_29 = -(1.0)
                    value_16 = value_29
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

_linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885 = False
def fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, local_t2p_l14100_0e704a95d7_0):
    "Generated function: fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885"
    global _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885, unit_e9a86ac3d944, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885 = True
    with state._heap.frame(state, (local_t2p_l14100_0e704a95d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l14101_e4461406a7_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l14101_e4461406a7_2)
                    value_5 = value_4
                local_t2p_l14102_8aef47703d_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_7:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_8 = local_t2p_l14100_0e704a95d7_0.get()
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_9)
                                    local_t2p_l14103_7e5e9b42ab_10 = value_10
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_12 = local_t2p_l14103_7e5e9b42ab_10
                                    value_13 = value_12 < 0.0
                                    value_14 = value_13
                                    if not value_13:
                                        value_15 = local_t2p_l14103_7e5e9b42ab_10
                                        value_16 = value_15 == 124.0
                                        value_14 = value_16
                                    value_17 = value_14
                                    if not value_14:
                                        value_18 = local_t2p_l14103_7e5e9b42ab_10
                                        value_19 = value_18 == 41.0
                                        value_17 = value_19
                                    if value_17:
                                        def value_20():
                                            nonlocal local_t2p_l14103_7e5e9b42ab_10
                                            _stmt_stack.append([])
                                            try:
                                                value_21 = local_t2p_l14102_8aef47703d_5.get()
                                                _stmt_stack[-1].append(value_21)
                                                raise _Return(value_21)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_20()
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
                                    value_22 = local_t2p_l14100_0e704a95d7_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_efc399a19347.fn_t2p_rt_regexp_ts_term_8510____769516074d(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    local_t2p_l14104_af280ef82c_24 = _roots.bind(_Cell(value_24))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_26 = local_t2p_l14102_8aef47703d_5.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = len(value_27.cells)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    value_30 = float(value_29)
                                    value_31 = value_30 == 0.0
                                    if value_31:
                                        def value_32():
                                            nonlocal local_t2p_l14103_7e5e9b42ab_10
                                            try:
                                                value_33 = local_t2p_l14104_af280ef82c_24.get()
                                                local_t2p_l14102_8aef47703d_5.value = value_33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_32()
                                    else:
                                        def value_34():
                                            nonlocal local_t2p_l14103_7e5e9b42ab_10
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l14100_0e704a95d7_0.get()
                                                _stmt_stack[-1].append(value_35)
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = (value_36._fields[14].get() if value_36._addressed & (1 << 14) else value_36._fields[14])
                                                if value_37:
                                                    with _roots.heap.statement_context:
                                                        value_38 = local_t2p_l14104_af280ef82c_24.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = local_t2p_l14102_8aef47703d_5.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_39, value_41)
                                                    try:
                                                        value_43 = local_t2p_l14104_af280ef82c_24.get()
                                                        local_t2p_l14102_8aef47703d_5.value = value_43
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_44 = local_t2p_l14102_8aef47703d_5.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = _Cell(value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = local_t2p_l14104_af280ef82c_24.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_45, value_47)
                                        value_34()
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

_linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90 = False
def fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, local_t2p_l14108_6d510dd045_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_number_8363____fc0204bc90"
    global _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90, unit_4fb770ef35bb, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90 = True
    with state._heap.frame(state, (local_t2p_l14108_6d510dd045_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14109_1a45bcfbde_1 = 0.0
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
                        value_3 = local_t2p_l14108_6d510dd045_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_4)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_6)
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
                            value_9 = local_t2p_l14109_1a45bcfbde_1
                            value_10 = value_9 * 10.0
                            value_11 = local_t2p_l14108_6d510dd045_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_12)
                            value_14 = value_13 - 48.0
                            value_15 = value_10 + value_14
                            local_t2p_l14109_1a45bcfbde_1 = value_15
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l14108_6d510dd045_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_17 = value_19
                            except PortableFault as value_20:
                                value_16 = value_20
                                value_17 = None
                            value_21 = local_t2p_l14108_6d510dd045_0.get()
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
                value_25 = local_t2p_l14109_1a45bcfbde_1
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

def fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, local_t2p_l14272_700bf69f6c_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14272_700bf69f6c_0.get()
            value_3 = value_2 == 33.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14272_700bf69f6c_0.get()
                value_6 = value_5 == 35.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14272_700bf69f6c_0.get()
                value_9 = value_8 == 37.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14272_700bf69f6c_0.get()
                value_12 = value_11 == 38.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l14272_700bf69f6c_0.get()
                value_15 = value_14 == 44.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l14272_700bf69f6c_0.get()
                value_18 = value_17 == 45.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l14272_700bf69f6c_0.get()
                value_21 = value_20 == 58.0
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l14272_700bf69f6c_0.get()
                value_24 = value_23 == 59.0
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l14272_700bf69f6c_0.get()
                value_27 = value_26 == 60.0
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l14272_700bf69f6c_0.get()
                value_30 = value_29 == 61.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l14272_700bf69f6c_0.get()
                value_33 = value_32 == 62.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l14272_700bf69f6c_0.get()
                value_36 = value_35 == 64.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l14272_700bf69f6c_0.get()
                value_39 = value_38 == 96.0
                value_37 = value_39
            value_40 = value_37
            if not value_37:
                value_41 = local_t2p_l14272_700bf69f6c_0.get()
                value_42 = value_41 == 126.0
                value_40 = value_42
            _leaf_result = value_40
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14272_700bf69f6c_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487 = False
def fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, local_t2p_l14276_f314fe9780_0, local_t2p_l14277_4d5e6d9832_1, local_t2p_l14278_141c25914e_2):
    "Generated function: fn_t2p_rt_regexp_ts_setTest_27846____3be3612487"
    global _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487 = True
    with state._heap.frame(state, (local_t2p_l14276_f314fe9780_0, local_t2p_l14277_4d5e6d9832_1, local_t2p_l14278_141c25914e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l14276_f314fe9780_0.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                        if value_6:
                            value_7 = 15.0
                        else:
                            value_7 = 11.0
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l14278_141c25914e_2.get()
                        if value_9:
                            value_10 = 1.0
                        else:
                            value_10 = 0.0
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l14277_4d5e6d9832_1.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_16 + 1.0
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_11, value_18], 3))
                        local_t2p_l14279_946f5ee4f4_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l14279_946f5ee4f4_19)
                    value_22 = value_21
                local_t2p_l14280_efe48d538d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l14280_efe48d538d_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l14280_efe48d538d_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l14277_4d5e6d9832_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l14280_efe48d538d_22
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = value_30.capacity
                try:
                    value_30.cells.append(_Cell(0.0))
                    value_32 = len(value_30.cells)
                    value_30.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_30.capacity != value_31:
                        value_30.owner = object()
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
                value_33 = local_t2p_l14280_efe48d538d_22
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5 = False
def fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, local_t2p_l14281_9ebb83d0cc_0):
    "Generated function: fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5"
    global _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5, unit_74a9ef478e7d, unit_8464c6923070, unit_881de94e997a, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5 = True
    with state._heap.frame(state, (local_t2p_l14281_9ebb83d0cc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l14281_9ebb83d0cc_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l14281_9ebb83d0cc_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14281_9ebb83d0cc_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(94.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_12, value_13)
                local_t2p_l14282_6e8eeb434d_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = _Vector([], 0)
                        local_t2p_l14283_941fdce2f7_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l14283_941fdce2f7_16)
                    value_19 = value_18
                local_t2p_l14284_f6aeeecd8e_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = _Vector([], 0)
                        local_t2p_l14285_bdc597be7c_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l14285_bdc597be7c_21)
                    value_24 = value_23
                local_t2p_l14286_8c88959ebe_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = _Vector([], 0)
                        local_t2p_l14287_4c59842fde_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l14287_4c59842fde_26)
                    value_29 = value_28
                local_t2p_l14288_4d26b6bd2f_29 = value_29
                _roots.scopes[-1].append(local_t2p_l14288_4d26b6bd2f_29)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14289_5d32c41753_30 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14290_ed5ac336a6_31 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l14281_9ebb83d0cc_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_34)
                        value_36 = value_35 != 93.0
                        value_37 = value_36
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_37:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l14281_9ebb83d0cc_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_39)
                                value_41 = value_40 < 0.0
                                if value_41:
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("Unterminated character class")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_43, value_44)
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
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_46 = _Vector([], 0)
                                        local_t2p_l14291_4c99cccc52_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_48 = _roots.keep(local_t2p_l14291_4c99cccc52_46)
                                    value_49 = value_48
                                local_t2p_l14292_3bb696eaf9_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_51 = _Vector([], 0)
                                        local_t2p_l14293_bd52679643_51 = _roots.bind(_Cell(value_51))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = _roots.keep(local_t2p_l14293_bd52679643_51)
                                    value_54 = value_53
                                local_t2p_l14294_aec904aa9f_54 = _roots.bind(_Cell(value_54))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l14295_2d1a0cfbee_55 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_57 = local_t2p_l14281_9ebb83d0cc_0.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_58)
                                value_60 = value_59 == 91.0
                                if value_60:
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        local_t2p_l14292_3bb696eaf9_49.value = value_63
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_64 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                                        value_67 = value_66
                                        if value_66:
                                            value_68 = local_t2p_l14281_9ebb83d0cc_0.get()
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_69)
                                            value_71 = value_70 == 92.0
                                            value_67 = value_71
                                        value_72 = value_67
                                        if value_67:
                                            value_73 = local_t2p_l14281_9ebb83d0cc_0.get()
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_74, value_75)
                                            value_77 = value_76 == 80.0
                                            value_78 = value_77
                                            if not value_77:
                                                value_79 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_80, value_81)
                                                value_83 = value_82 == 112.0
                                                value_78 = value_83
                                            value_72 = value_78
                                        if value_72:
                                            def value_84():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55
                                                try:
                                                    value_85 = None
                                                    try:
                                                        value_87 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_86 = value_88
                                                    except PortableFault as value_89:
                                                        value_85 = value_89
                                                        value_86 = None
                                                    value_90 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    if value_90 is None:
                                                        raise PortableFault(1, None)
                                                    value_91 = value_90.get()
                                                    value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                                    value_93 = value_92 + 1.0
                                                    if value_85 is not None:
                                                        raise value_85
                                                    value_86._cell(1).value = value_93
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_94 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _Cell(value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(True)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, value_95, value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    local_t2p_l14292_3bb696eaf9_49.value = value_97
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_84()
                                        else:
                                            def value_98():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55
                                                _stmt_stack.append([])
                                                try:
                                                    value_99 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l14294_aec904aa9f_54.get()
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = unit_881de94e997a.fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, value_100, value_102)
                                                    local_t2p_l14296_350315d211_103 = value_103
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_105 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_106)
                                                    value_108 = value_107 == 45.0
                                                    value_109 = value_108
                                                    if value_108:
                                                        value_110 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_111, value_112)
                                                        value_114 = value_113 != 45.0
                                                        value_109 = value_114
                                                    if value_109:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_115 = None
                                                                try:
                                                                    value_117 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                                    if value_117 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_118 = value_117.get()
                                                                    value_116 = value_118
                                                                except PortableFault as value_119:
                                                                    value_115 = value_119
                                                                    value_116 = None
                                                                value_120 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                                if value_120 is None:
                                                                    raise PortableFault(1, None)
                                                                value_121 = value_120.get()
                                                                value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                                                                value_123 = value_122 + 1.0
                                                                if value_115 is not None:
                                                                    raise value_115
                                                                value_116._cell(1).value = value_123
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_124 = _Vector([], 0)
                                                                        local_t2p_l14297_4030e8593a_124 = _roots.bind(_Cell(value_124))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_126 = _roots.keep(local_t2p_l14297_4030e8593a_124)
                                                                    value_127 = value_126
                                                                local_t2p_l14298_02014de85d_127 = value_127
                                                                _roots.scopes[-1].append(local_t2p_l14298_02014de85d_127)
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l14296_350315d211_103
                                                                value_130 = not (value_129)
                                                                value_131 = value_130
                                                                if not value_130:
                                                                    value_132 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = _Cell(value_132)
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = local_t2p_l14298_02014de85d_127
                                                                    value_135 = _Cell(value_134)
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = unit_881de94e997a.fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, value_133, value_135)
                                                                    value_137 = not (value_136)
                                                                    value_131 = value_137
                                                                if value_131:
                                                                    with _roots.heap.statement_context:
                                                                        value_138 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell("Invalid character class")
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_139, value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        _roots.operands[0].append(value_141)
                                                                        return (value_141,)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_142 = local_t2p_l14294_aec904aa9f_54.get()
                                                                _stmt_stack[-1].append(value_142)
                                                                if value_142 is None:
                                                                    raise PortableFault(1, None)
                                                                value_143 = value_142.get()
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = 0.0
                                                                if math.isnan(value_144):
                                                                    value_144 = 0
                                                                elif math.isinf(value_144):
                                                                    value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                                                                else:
                                                                    value_144 = int(value_144)
                                                                value_145 = int(value_144) & ((1 << 64) - 1)
                                                                if value_145 < 0 or value_145 >= len(value_143.cells):
                                                                    raise PortableFault(1, None)
                                                                value_146 = value_143.cells[value_145].get()
                                                                value_147 = local_t2p_l14298_02014de85d_127
                                                                if value_147 is None:
                                                                    raise PortableFault(1, None)
                                                                value_148 = value_147.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = 0.0
                                                                if math.isnan(value_149):
                                                                    value_149 = 0
                                                                elif math.isinf(value_149):
                                                                    value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                                                else:
                                                                    value_149 = int(value_149)
                                                                value_150 = int(value_149) & ((1 << 64) - 1)
                                                                if value_150 < 0 or value_150 >= len(value_148.cells):
                                                                    raise PortableFault(1, None)
                                                                value_151 = value_148.cells[value_150].get()
                                                                value_152 = value_146 > value_151
                                                                if value_152:
                                                                    with _roots.heap.statement_context:
                                                                        value_153 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                                        _stmt_stack[-1].append(value_153)
                                                                        value_154 = _Cell(value_153)
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = _Cell("Range out of order in character class")
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_154, value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        _roots.operands[0].append(value_156)
                                                                        return (value_156,)
                                                                else:
                                                                    pass
                                                            try:
                                                                value_157 = None
                                                                try:
                                                                    value_159 = local_t2p_l14294_aec904aa9f_54.get()
                                                                    if value_159 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_160 = value_159.get()
                                                                    value_158 = value_160
                                                                except PortableFault as value_161:
                                                                    value_157 = value_161
                                                                    value_158 = None
                                                                value_162 = 1.0
                                                                if math.isnan(value_162):
                                                                    value_162 = 0
                                                                elif math.isinf(value_162):
                                                                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                                                else:
                                                                    value_162 = int(value_162)
                                                                value_163 = int(value_162) & ((1 << 64) - 1)
                                                                value_164 = local_t2p_l14298_02014de85d_127
                                                                if value_164 is None:
                                                                    raise PortableFault(1, None)
                                                                value_165 = value_164.get()
                                                                value_166 = 0.0
                                                                if math.isnan(value_166):
                                                                    value_166 = 0
                                                                elif math.isinf(value_166):
                                                                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                                                else:
                                                                    value_166 = int(value_166)
                                                                value_167 = int(value_166) & ((1 << 64) - 1)
                                                                if value_167 < 0 or value_167 >= len(value_165.cells):
                                                                    raise PortableFault(1, None)
                                                                value_168 = value_165.cells[value_167].get()
                                                                if value_157 is not None:
                                                                    raise value_157
                                                                if value_163 < 0 or value_163 >= len(value_158.cells):
                                                                    raise PortableFault(1, None)
                                                                value_158.cells[value_163].value = value_168
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                local_t2p_l14295_2d1a0cfbee_55 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                    else:
                                                        pass
                                            _forwarded = value_98()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l14281_9ebb83d0cc_0.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_170)
                                local_t2p_l14299_691187fc18_171 = value_171
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l14299_691187fc18_171
                                value_174 = value_173 == 38.0
                                value_175 = value_174
                                if not value_174:
                                    value_176 = local_t2p_l14299_691187fc18_171
                                    value_177 = value_176 == 45.0
                                    value_175 = value_177
                                value_178 = value_175
                                if value_175:
                                    value_179 = local_t2p_l14281_9ebb83d0cc_0.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_180, value_181)
                                    value_183 = local_t2p_l14299_691187fc18_171
                                    value_184 = value_182 == value_183
                                    value_178 = value_184
                                if value_178:
                                    value_186 = local_t2p_l14299_691187fc18_171
                                    value_185 = value_186
                                else:
                                    value_185 = 0.0
                                local_t2p_l14300_60e974d044_186 = value_185
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l14290_ed5ac336a6_31
                                value_189 = value_188 == 0.0
                                if value_189:
                                    try:
                                        value_190 = local_t2p_l14300_60e974d044_186
                                        local_t2p_l14289_5d32c41753_30 = value_190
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
                                value_191 = local_t2p_l14289_5d32c41753_30
                                value_192 = value_191 != 0.0
                                if value_192:
                                    _stmt_stack.append([])
                                    try:
                                        value_193 = local_t2p_l14295_2d1a0cfbee_55
                                        value_194 = value_193
                                        if not value_193:
                                            value_195 = local_t2p_l14300_60e974d044_186
                                            value_196 = local_t2p_l14289_5d32c41753_30
                                            value_197 = value_195 != value_196
                                            value_198 = value_197
                                            if value_197:
                                                value_199 = local_t2p_l14299_691187fc18_171
                                                value_200 = value_199 != 93.0
                                                value_198 = value_200
                                            value_194 = value_198
                                        if value_194:
                                            def value_201():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                _stmt_stack.append([])
                                                try:
                                                    value_202 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = _Cell("Invalid set operation in character class")
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_203, value_204)
                                                    _stmt_stack[-1].append(value_205)
                                                    _roots.operands[0].append(value_205)
                                                    return (value_205,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_201()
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
                                        value_206 = local_t2p_l14292_3bb696eaf9_49.get()
                                        _stmt_stack[-1].append(value_206)
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = len(value_207.cells)
                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                        value_210 = float(value_209)
                                        value_211 = value_210 == 0.0
                                        if value_211:
                                            def value_212():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                _stmt_stack.append([])
                                                try:
                                                    value_213 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = local_t2p_l14294_aec904aa9f_54.get()
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = _Cell(False)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_214, value_218, value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    local_t2p_l14292_3bb696eaf9_49.value = value_220
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_212()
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
                                        value_221 = local_t2p_l14288_4d26b6bd2f_29
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = local_t2p_l14292_3bb696eaf9_49.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = local_t2p_l14290_ed5ac336a6_31
                                        value_228 = value_227 > 0.0
                                        value_229 = value_228
                                        if value_228:
                                            value_230 = local_t2p_l14289_5d32c41753_30
                                            value_231 = value_230 == 45.0
                                            value_229 = value_231
                                        value_232 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, value_224, value_226, value_232)
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _Cell(value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_222, value_234)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_236 = local_t2p_l14300_60e974d044_186
                                        value_237 = value_236 != 0.0
                                        if value_237:
                                            def value_238():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = _Cell("Invalid set operation in character class")
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_240, value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    _roots.operands[0].append(value_242)
                                                    return (value_242,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_238()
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
                                        value_243 = local_t2p_l14292_3bb696eaf9_49.get()
                                        _stmt_stack[-1].append(value_243)
                                        if value_243 is None:
                                            raise PortableFault(1, None)
                                        value_244 = value_243.get()
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = len(value_244.cells)
                                        value_246 = int(value_245) & ((1 << 64) - 1)
                                        value_247 = float(value_246)
                                        value_248 = value_247 > 0.0
                                        if value_248:
                                            def value_249():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                with _roots.heap.statement_context:
                                                    value_250 = local_t2p_l14284_f6aeeecd8e_19.get()
                                                    _stmt_stack[-1].append(value_250)
                                                    if value_250 is None:
                                                        raise PortableFault(1, None)
                                                    value_251 = value_250.get()
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = local_t2p_l14292_3bb696eaf9_49.get()
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = value_251.capacity
                                                    try:
                                                        value_251.cells.append(_Cell(value_252))
                                                        value_254 = len(value_251.cells)
                                                        value_251.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                                                        if value_251.capacity != value_253:
                                                            value_251.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_249()
                                        else:
                                            def value_255():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                _stmt_stack.append([])
                                                try:
                                                    value_256 = local_t2p_l14286_8c88959ebe_24.get()
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = local_t2p_l14294_aec904aa9f_54.get()
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_257, value_259)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_255()
                            try:
                                value_261 = local_t2p_l14290_ed5ac336a6_31
                                value_262 = value_261 + 1.0
                                local_t2p_l14290_ed5ac336a6_31 = value_262
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_263 = local_t2p_l14300_60e974d044_186
                                value_264 = value_263 != 0.0
                                if value_264:
                                    try:
                                        value_265 = None
                                        try:
                                            value_267 = local_t2p_l14281_9ebb83d0cc_0.get()
                                            if value_267 is None:
                                                raise PortableFault(1, None)
                                            value_268 = value_267.get()
                                            value_266 = value_268
                                        except PortableFault as value_269:
                                            value_265 = value_269
                                            value_266 = None
                                        value_270 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        if value_270 is None:
                                            raise PortableFault(1, None)
                                        value_271 = value_270.get()
                                        value_272 = (value_271._fields[1].get() if value_271._addressed & (1 << 1) else value_271._fields[1])
                                        value_273 = value_272 + 2.0
                                        if value_265 is not None:
                                            raise value_265
                                        value_266._cell(1).value = value_273
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_274 = local_t2p_l14281_9ebb83d0cc_0.get()
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell(value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_275)
                                        value_277 = value_276 == 93.0
                                        value_278 = value_277
                                        if not value_277:
                                            value_279 = local_t2p_l14281_9ebb83d0cc_0.get()
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_280)
                                            value_282 = local_t2p_l14300_60e974d044_186
                                            value_283 = value_281 == value_282
                                            value_278 = value_283
                                        if value_278:
                                            def value_284():
                                                nonlocal local_t2p_l14282_6e8eeb434d_14, local_t2p_l14289_5d32c41753_30, local_t2p_l14290_ed5ac336a6_31, local_t2p_l14295_2d1a0cfbee_55, local_t2p_l14299_691187fc18_171, local_t2p_l14300_60e974d044_186
                                                _stmt_stack.append([])
                                                try:
                                                    value_285 = local_t2p_l14281_9ebb83d0cc_0.get()
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell("Invalid character in character class")
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_286, value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    _roots.operands[0].append(value_288)
                                                    return (value_288,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_284()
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
                            except (_Return, _Thrown) as _stmt_error:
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
                value_289 = None
                try:
                    value_291 = local_t2p_l14281_9ebb83d0cc_0.get()
                    if value_291 is None:
                        raise PortableFault(1, None)
                    value_292 = value_291.get()
                    value_290 = value_292
                except PortableFault as value_293:
                    value_289 = value_293
                    value_290 = None
                value_294 = local_t2p_l14281_9ebb83d0cc_0.get()
                if value_294 is None:
                    raise PortableFault(1, None)
                value_295 = value_294.get()
                value_296 = (value_295._fields[1].get() if value_295._addressed & (1 << 1) else value_295._fields[1])
                value_297 = value_296 + 1.0
                if value_289 is not None:
                    raise value_289
                value_290._cell(1).value = value_297
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_298 = local_t2p_l14289_5d32c41753_30
                value_299 = value_298 != 0.0
                if value_299:
                    _stmt_stack.append([])
                    try:
                        value_300 = local_t2p_l14288_4d26b6bd2f_29
                        if value_300 is None:
                            raise PortableFault(1, None)
                        value_301 = value_300.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = value_301.capacity
                        try:
                            value_301.cells.append(_Cell(2.0))
                            value_303 = len(value_301.cells)
                            value_301.capacity = value_302 if value_303 <= value_302 else max(value_303, max(1, value_302 * 2))
                            if value_301.capacity != value_302:
                                value_301.owner = object()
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
                        value_304 = local_t2p_l14288_4d26b6bd2f_29
                        if value_304 is None:
                            raise PortableFault(1, None)
                        value_305 = value_304.get()
                        _stmt_stack[-1].append(value_305)
                        value_306 = value_305.capacity
                        try:
                            value_305.cells.append(_Cell(1.0))
                            value_307 = len(value_305.cells)
                            value_305.capacity = value_306 if value_307 <= value_306 else max(value_307, max(1, value_306 * 2))
                            if value_305.capacity != value_306:
                                value_305.owner = object()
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
                        value_308 = local_t2p_l14284_f6aeeecd8e_19.get()
                        _stmt_stack[-1].append(value_308)
                        if value_308 is None:
                            raise PortableFault(1, None)
                        value_309 = value_308.get()
                        _stmt_stack[-1].append(value_309)
                        value_310 = local_t2p_l14288_4d26b6bd2f_29
                        value_311 = value_309.capacity
                        try:
                            value_309.cells.append(_Cell(value_310))
                            value_312 = len(value_309.cells)
                            value_309.capacity = value_311 if value_312 <= value_311 else max(value_312, max(1, value_311 * 2))
                            if value_309.capacity != value_311:
                                value_309.owner = object()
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
                value_313 = local_t2p_l14284_f6aeeecd8e_19.get()
                _stmt_stack[-1].append(value_313)
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313.get()
                _stmt_stack[-1].append(value_314)
                value_315 = len(value_314.cells)
                value_316 = int(value_315) & ((1 << 64) - 1)
                value_317 = float(value_316)
                value_318 = value_317 == 0.0
                if value_318:
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l14281_9ebb83d0cc_0.get()
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = local_t2p_l14286_8c88959ebe_24.get()
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = local_t2p_l14282_6e8eeb434d_14
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_320, value_324, value_326)
                        _stmt_stack[-1].append(value_327)
                        _roots.operands[0].append(value_327)
                        return value_327
                    except (_Return, _Thrown) as _stmt_error:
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
                value_328 = local_t2p_l14286_8c88959ebe_24.get()
                _stmt_stack[-1].append(value_328)
                if value_328 is None:
                    raise PortableFault(1, None)
                value_329 = value_328.get()
                _stmt_stack[-1].append(value_329)
                value_330 = len(value_329.cells)
                value_331 = int(value_330) & ((1 << 64) - 1)
                value_332 = float(value_331)
                value_333 = value_332 > 0.0
                if value_333:
                    _stmt_stack.append([])
                    try:
                        value_334 = local_t2p_l14284_f6aeeecd8e_19.get()
                        _stmt_stack[-1].append(value_334)
                        if value_334 is None:
                            raise PortableFault(1, None)
                        value_335 = value_334.get()
                        _stmt_stack[-1].append(value_335)
                        value_336 = local_t2p_l14281_9ebb83d0cc_0.get()
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = local_t2p_l14286_8c88959ebe_24.get()
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(False)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_337, value_341, value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = value_335.capacity
                        try:
                            value_335.cells.append(_Cell(value_343))
                            value_345 = len(value_335.cells)
                            value_335.capacity = value_344 if value_345 <= value_344 else max(value_345, max(1, value_344 * 2))
                            if value_335.capacity != value_344:
                                value_335.owner = object()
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
                value_346 = local_t2p_l14284_f6aeeecd8e_19.get()
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_efc399a19347.fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, value_347)
                _stmt_stack[-1].append(value_348)
                local_t2p_l14301_10aeac050f_348 = value_348
                _roots.scopes[-1].append(local_t2p_l14301_10aeac050f_348)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_350 = local_t2p_l14282_6e8eeb434d_14
                value_351 = not (value_350)
                if value_351:
                    try:
                        value_352 = local_t2p_l14301_10aeac050f_348
                        _roots.operands[0].append(value_352)
                        return value_352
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
                value_353 = local_t2p_l14281_9ebb83d0cc_0.get()
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = local_t2p_l14301_10aeac050f_348
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(True)
                _stmt_stack[-1].append(value_357)
                value_358 = fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, value_354, value_356, value_357)
                _stmt_stack[-1].append(value_358)
                local_t2p_l14302_6aba91ec07_358 = value_358
                _roots.scopes[-1].append(local_t2p_l14302_6aba91ec07_358)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_360 = local_t2p_l14302_6aba91ec07_358
                if value_360 is None:
                    raise PortableFault(1, None)
                value_361 = value_360.get()
                _stmt_stack[-1].append(value_361)
                value_362 = value_361.capacity
                try:
                    value_361.cells.append(_Cell(2.0))
                    value_363 = len(value_361.cells)
                    value_361.capacity = value_362 if value_363 <= value_362 else max(value_363, max(1, value_362 * 2))
                    if value_361.capacity != value_362:
                        value_361.owner = object()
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
                value_364 = local_t2p_l14302_6aba91ec07_358
                if value_364 is None:
                    raise PortableFault(1, None)
                value_365 = value_364.get()
                _stmt_stack[-1].append(value_365)
                value_366 = value_365.capacity
                try:
                    value_365.cells.append(_Cell(1.0))
                    value_367 = len(value_365.cells)
                    value_365.capacity = value_366 if value_367 <= value_366 else max(value_367, max(1, value_366 * 2))
                    if value_365.capacity != value_366:
                        value_365.owner = object()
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
                value_368 = local_t2p_l14302_6aba91ec07_358
                _roots.operands[0].append(value_368)
                return value_368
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352 = False
def fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("unicode")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get unicode")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("u")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790 = False
def fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790, unit_4fb770ef35bb, unit_5229676a188f, unit_8464c6923070, unit_881de94e997a, unit_8bbb157562b1, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_1()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1):
                        return unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933, invoke, clone, state._function_code(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb(state, value_3, value_6, value_9, value_12, value_15, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb = False
def fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb, unit_232313f05355, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_e6652cdee45c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.match]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735 = False
def fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735, unit_232313f05355, unit_4fb770ef35bb, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.replace]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e9fa942e03 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_compiledSources_2105____38235ff84a(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_af87eb4903 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00(state)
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
