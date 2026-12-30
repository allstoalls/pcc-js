# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, local_t2p_l14_1e0578a88a_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peek_3668____dae4503c87"
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l14_1e0578a88a_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l14_1e0578a88a_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = value_20
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_13 = value_23
                else:
                    value_24 = -(1.0)
                    value_13 = value_24
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_number_8333____30f16e07ef = False
def fn_t2p_rt_regexp_ts_number_8333____30f16e07ef(state, local_t2p_l59_1390630493_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_number_8333____30f16e07ef"
    global _linked_fn_t2p_rt_regexp_ts_number_8333____30f16e07ef, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_number_8333____30f16e07ef:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_number_8333____30f16e07ef = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l60_9f8a8b22eb_1 = 0.0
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
                        value_3 = local_t2p_l59_1390630493_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_4)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_6)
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
                            value_9 = local_t2p_l60_9f8a8b22eb_1
                            value_10 = value_9 * 10.0
                            value_11 = local_t2p_l59_1390630493_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_12)
                            value_14 = value_13 - 48.0
                            value_15 = value_10 + value_14
                            local_t2p_l60_9f8a8b22eb_1 = value_15
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l59_1390630493_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_17 = value_19
                            except PortableFault as value_20:
                                value_16 = value_20
                                value_17 = None
                            value_21 = local_t2p_l59_1390630493_0.get()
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
                value_25 = local_t2p_l60_9f8a8b22eb_1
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

_linked_fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0 = False
def fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2):
    "Generated function: fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0"
    global _linked_fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0 = True
    with state._heap.frame(state, (local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l194_cfeac37c04_0.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                        if value_6:
                            value_7 = 17.0
                        else:
                            value_7 = 3.0
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l195_c327a541d6_1.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = len(value_10.cells)
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        if 2.0 == 0.0:
                            value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 2.0))
                        else:
                            value_14 = value_13 / 2.0
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l196_c7afb23433_2.get()
                        if value_16:
                            value_17 = 1.0
                        else:
                            value_17 = 0.0
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_15, value_18], 3))
                        local_t2p_l197_205f8a75d2_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l197_205f8a75d2_19)
                    value_22 = value_21
                local_t2p_l198_da5bf2b888_22 = value_22
                _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l198_da5bf2b888_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l195_c327a541d6_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l198_da5bf2b888_22
                _roots.operands[0].append(value_29)
                return value_29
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

def fn_t2p_rt_regexp_ts_isWordChar_34029____2824c6b018(state, local_t2p_l300_5837fcac6d_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isWordChar_34029____2824c6b018"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l300_5837fcac6d_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l300_5837fcac6d_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l300_5837fcac6d_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l300_5837fcac6d_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                value_7 = value_10
            value_13 = value_7
            if not value_7:
                value_14 = local_t2p_l300_5837fcac6d_0.get()
                value_15 = value_14 == 95.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l300_5837fcac6d_0.get()
                value_18 = value_17 >= 97.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l300_5837fcac6d_0.get()
                    value_21 = value_20 <= 122.0
                    value_19 = value_21
                value_16 = value_19
            _leaf_result = value_16
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l300_5837fcac6d_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3 = False
def fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, local_t2p_l483_22f2ebc3d5_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3"
    global _linked_fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3 = True
    with state._heap.frame(state, (local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, local_t2p_l483_22f2ebc3d5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l482_951451dd01_1.get()
                value_5 = local_t2p_l481_b96326ab50_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_4 < value_9
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l483_22f2ebc3d5_2.get()
                    value_11 = value_12
                if value_11:
                    value_14 = local_t2p_l482_951451dd01_1.get()
                    value_15 = local_t2p_l481_b96326ab50_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l482_951451dd01_1.get()
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(True)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_16, value_18, value_19)
                    value_21 = value_14 + value_20
                    value_13 = value_21
                else:
                    value_22 = local_t2p_l482_951451dd01_1.get()
                    value_23 = value_22 + 1.0
                    value_13 = value_23
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5 = False
def fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5(state, local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5, unit_232313f05355, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5 = True
    with state._heap.frame(state, (local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l504_6040cb87d3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l504_6040cb87d3_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                            local_t2p_l506_edb8dfdf9f_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l506_edb8dfdf9f_10
                            value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                            value_14 = value_13 == 24
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l506_edb8dfdf9f_10
                                    if value_15.tag != 24:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[0].get()
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = local_t2p_l504_6040cb87d3_0.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = local_t2p_l505_c54c4e8bce_1.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_16.invoke(value_17, value_18)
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
                value_20 = local_t2p_l504_6040cb87d3_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_efc399a19347.fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660(state, value_21)
                value_23 = value_22 + ""
                value_24 = "Method %RegExpStringIteratorPrototype%.next called on incompatible receiver " + value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_25)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8 = False
def fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67395_done___in_4a1ee548c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_67395____52e3cbe914(state)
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
