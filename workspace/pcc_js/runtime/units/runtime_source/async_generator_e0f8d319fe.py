# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s4173796e6347656e657261746f72526571756573745f31333935"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_capability_38a5be91af(self):
        return self._cell(2)

class Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s44656c6567617465644974657261746f725f31373232"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_synchronous_c1c96793d6(self):
        return self._cell(0)

    @property
    def _slot_iterator_ef9baedff2(self):
        return self._cell(1)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(2)

    @property
    def _slot_continuation_18274cfeee(self):
        return self._cell(3)

class Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s4173796e6347656e657261746f7253746174655f31383336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_delegated_cb04073e57(self):
        return self._cell(0)

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(1)

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(2)

    @property
    def _slot_queue_00b109cf11(self):
        return self._cell(3)

    @property
    def _slot_head_9f2e6d33a3(self):
        return self._cell(4)

_linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507 = False
def fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507"
    global _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l6_67104717c4_3 = value_3
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6_67104717c4_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6_67104717c4_3
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("done")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5_b0cb50bf84_1.get()
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                state._heap.poll()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_12, value_13, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l6_67104717c4_3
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

_linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227 = False
def fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_settle_3065____1622931227"
    global _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8_73d7c64049_1.get()
                value_6 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_7 = value_5 == value_6
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            try:
                                value_14 = local_t2p_l9_48b1474cb7_2.get()
                                value_15 = _Cell(value_14)
                                value_16 = _Vector([value_15], 1)
                                local_t2p_l11_3de17e38ad_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l11_3de17e38ad_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_20)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        state._heap.poll()
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l9_48b1474cb7_2.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l10_bfb1783f2d_3.get()
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, value_29, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _roots.keep(_Vector([value_33], 1))
                                local_t2p_l12_ce5cecb714_34 = _roots.bind(_Cell(value_34))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l12_ce5cecb714_34)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_25, value_27, value_38)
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
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, local_t2p_l13_7c5e0b83ce_0) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l13_7c5e0b83ce_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = local_t2p_l13_7c5e0b83ce_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
            value_12 = value_8 - value_11
            _leaf_result = value_12
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l13_7c5e0b83ce_0, _leaf_result))

def fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_completeStep_3_5302851592"
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_6)
                value_8 = value_7 == 0.0
                if value_8:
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
                value_9 = local_t2p_l14_1e0578a88a_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = local_t2p_l14_1e0578a88a_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_18 = value_12.cells[value_17].get()
                local_t2p_l18_8601e4b9fd_18 = value_18
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l14_1e0578a88a_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l14_1e0578a88a_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
                value_28 = value_27 + 1.0
                if value_20 is not None:
                    raise value_20
                value_21._cell(4).value = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_29 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                value_32 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_31 == value_38
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = None
                        try:
                            value_42 = local_t2p_l14_1e0578a88a_0.get()
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_41 = value_43
                        except PortableFault as value_44:
                            value_40 = value_44
                            value_41 = None
                        with _roots.heap.scope_context:
                            try:
                                value_45 = _Vector([], 0)
                                local_t2p_l19_4c1a73dcb3_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l19_4c1a73dcb3_45)
                            value_48 = value_47
                        if value_40 is not None:
                            raise value_40
                        value_41._cell(3).value = value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = None
                        try:
                            value_51 = local_t2p_l14_1e0578a88a_0.get()
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_50 = value_52
                        except PortableFault as value_53:
                            value_49 = value_53
                            value_50 = None
                        if value_49 is not None:
                            raise value_49
                        value_50._cell(4).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l14_1e0578a88a_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                        value_57 = value_56 >= 16.0
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l14_1e0578a88a_0.get()
                            _stmt_stack[-1].append(value_59)
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                            value_62 = value_61 * 2.0
                            value_63 = local_t2p_l14_1e0578a88a_0.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[3].get() if value_64._addressed & (1 << 3) else value_64._fields[3])
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = len(value_66.cells)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            value_69 = float(value_68)
                            value_70 = value_62 >= value_69
                            value_58 = value_70
                        if value_58:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_71 = _Vector([], 0)
                                            local_t2p_l20_414de710bd_71 = _roots.bind(_Cell(value_71))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_73 = _roots.keep(local_t2p_l20_414de710bd_71)
                                        value_74 = value_73
                                    local_t2p_l21_5df930dc86_74 = _roots.bind(_Cell(value_74))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_76 = local_t2p_l14_1e0578a88a_0.get()
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                        local_t2p_l22_ac72df1520_78 = value_78
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_80 = local_t2p_l22_ac72df1520_78
                                                value_81 = local_t2p_l14_1e0578a88a_0.get()
                                                if value_81 is None:
                                                    raise PortableFault(1, None)
                                                value_82 = value_81.get()
                                                value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                                                if value_83 is None:
                                                    raise PortableFault(1, None)
                                                value_84 = value_83.get()
                                                value_85 = len(value_84.cells)
                                                value_86 = int(value_85) & ((1 << 64) - 1)
                                                value_87 = float(value_86)
                                                value_88 = value_80 < value_87
                                                value_89 = value_88
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_89:
                                                break
                                            try:
                                                def value_90():
                                                    nonlocal local_t2p_l22_ac72df1520_78
                                                    with _roots.heap.statement_context:
                                                        value_91 = local_t2p_l21_5df930dc86_74.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = local_t2p_l14_1e0578a88a_0.get()
                                                        _stmt_stack[-1].append(value_93)
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                                                        _stmt_stack[-1].append(value_95)
                                                        if value_95 is None:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = local_t2p_l22_ac72df1520_78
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
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = value_92.capacity
                                                        try:
                                                            value_92.cells.append(_Cell(value_100))
                                                            value_102 = len(value_92.cells)
                                                            value_92.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                                                            if value_92.capacity != value_101:
                                                                value_92.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_90()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_103():
                                                    nonlocal local_t2p_l22_ac72df1520_78
                                                    try:
                                                        value_104 = local_t2p_l22_ac72df1520_78
                                                        value_105 = value_104 + 1.0
                                                        local_t2p_l22_ac72df1520_78 = value_105
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_103()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_106 = None
                                    try:
                                        value_108 = local_t2p_l14_1e0578a88a_0.get()
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        value_107 = value_109
                                    except PortableFault as value_110:
                                        value_106 = value_110
                                        value_107 = None
                                    value_111 = local_t2p_l21_5df930dc86_74.get()
                                    if value_106 is not None:
                                        raise value_106
                                    value_107._cell(3).value = value_111
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_112 = None
                                    try:
                                        value_114 = local_t2p_l14_1e0578a88a_0.get()
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114.get()
                                        value_113 = value_115
                                    except PortableFault as value_116:
                                        value_112 = value_116
                                        value_113 = None
                                    if value_112 is not None:
                                        raise value_112
                                    value_113._cell(4).value = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l18_8601e4b9fd_18
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[2].get() if value_118._addressed & (1 << 2) else value_118._fields[2])
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l15_c11a0aeb31_1.get()
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l16_0ee134e0ea_2.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l17_abcbcd630c_3.get()
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_120, value_122, value_124, value_126)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, local_t2p_l23_70c7383ef8_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b"
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l23_70c7383ef8_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l24_80c640f929_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l24_80c640f929_13)
                    value_16 = value_15
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l25_e68f9c066f_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l25_e68f9c066f_22)
                    value_25 = value_24
                if value_17 is not None:
                    raise value_17
                value_18._cell(0).value = value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387 = False
def fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, local_t2p_l26_3953cfda15_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387"
    global _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387 = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_2 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_2:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_3 = local_t2p_l26_3953cfda15_0.get()
                                _stmt_stack[-1].append(value_3)
                                value_4 = _Cell(value_3)
                                _stmt_stack[-1].append(value_4)
                                value_5 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_4)
                                value_6 = value_5 == 0.0
                                if value_6:
                                    _stmt_stack.append([])
                                    try:
                                        value_7 = local_t2p_l26_3953cfda15_0.get()
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell(value_7)
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, value_8)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_10 = local_t2p_l26_3953cfda15_0.get()
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = local_t2p_l26_3953cfda15_0.get()
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_13.cells[value_18].get()
                                local_t2p_l27_bbe1d21ecf_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l27_bbe1d21ecf_19
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    _stmt_stack.append([])
                                    try:
                                        value_26 = local_t2p_l26_3953cfda15_0.get()
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, value_27)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_29 = local_t2p_l26_3953cfda15_0.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l27_bbe1d21ecf_19
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l27_bbe1d21ecf_19
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                value_38 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                value_39 = value_37 == value_38
                                if value_39:
                                    value_41 = local_t2p_l27_bbe1d21ecf_19
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                    _stmt_stack[-1].append(value_43)
                                    value_40 = value_43
                                else:
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_44)
                                    state._heap.poll()
                                    value_40 = value_44
                                value_45 = _Cell(value_40)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(True)
                                _stmt_stack[-1].append(value_46)
                                value_47 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_30, value_34, value_45, value_46)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8 = False
def fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, local_t2p_l28_fa5f01525c_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8"
    global _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8, unit_8bbb157562b1, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l28_fa5f01525c_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.get()
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l28_fa5f01525c_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = local_t2p_l28_fa5f01525c_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_17 = value_11.cells[value_16].get()
                local_t2p_l29_4c5d1997b2_17 = value_17
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        return value_23(value_25)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8), (state, capture0,))
                value_26 = _roots.keep(value_23(value_22))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_19, value_20, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l30_f4b3324412_28 = value_28
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(1.0)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l31_c45a39a612_39 = value_39
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l29_4c5d1997b2_17
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l30_f4b3324412_28
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l31_c45a39a612_39
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_46, value_48, value_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_42:
                        if value_42.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l32_adacdc6612_51 = _roots.bind(_Cell(value_42.value))
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l28_fa5f01525c_0.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l32_adacdc6612_51.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(True)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_54, value_56, value_58, value_59)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l28_fa5f01525c_0.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_62)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_42:
                    value_41 = value_42
                if not isinstance(value_41, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_41):
                            pass
                    except BaseException as value_42:
                        value_41 = value_42
                if value_41 is not None:
                    raise value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714 = False
def fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714"
    global _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l33_2273933e52_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = 0.0
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                local_t2p_l36_817f2a98e4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l36_817f2a98e4_10
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                if value_12 is not None:
                    raise value_12
                value_13._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l33_2273933e52_0.get()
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
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 > 0.0
                if value_24:
                    with _roots.heap.scope_context:
                        try:
                            value_25 = local_t2p_l33_2273933e52_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = 0.0
                            if math.isnan(value_29):
                                value_29 = 0
                            elif math.isinf(value_29):
                                value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                            else:
                                value_29 = int(value_29)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            if value_30 < 0 or value_30 >= len(value_28.cells):
                                raise PortableFault(1, None)
                            value_31 = value_28.cells[value_30].get()
                            local_t2p_l37_91a9f6584d_31 = value_31
                            _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_31)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = None
                            try:
                                value_35 = local_t2p_l33_2273933e52_0.get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_34 = value_36
                            except PortableFault as value_37:
                                value_33 = value_37
                                value_34 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = _Vector([], 0)
                                    local_t2p_l38_1ba6fabe56_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = _roots.keep(local_t2p_l38_1ba6fabe56_38)
                                value_41 = value_40
                            if value_33 is not None:
                                raise value_33
                            value_34._cell(0).value = value_41
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = None
                            try:
                                value_44 = local_t2p_l36_817f2a98e4_10
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            except PortableFault as value_46:
                                value_42 = value_46
                                value_43 = None
                            value_47 = local_t2p_l34_ff37ecc8ca_1.get()
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l35_b2aa569bbd_2.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l37_91a9f6584d_31
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            def value_53(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_54 = capture0.get()
                                    value_55 = _Cell(value_54)
                                    value_56 = capture1.get()
                                    value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                                    value_58 = _Cell(value_57)
                                    value_59 = capture2.get()
                                    value_60 = _Cell(value_59)
                                    return value_53(value_55, value_58, value_60)
                                return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa), (state, capture0, capture1, capture2,))
                            value_61 = _roots.keep(value_53(value_48, value_50, value_52))
                            if value_42 is not None:
                                raise value_42
                            value_43._cell(4).value = value_61
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l34_ff37ecc8ca_1.get()
                        value_63 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_64 = value_62 == value_63
                        if value_64:
                            try:
                                value_65 = None
                                try:
                                    value_67 = local_t2p_l36_817f2a98e4_10
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_66 = value_68
                                except PortableFault as value_69:
                                    value_65 = value_69
                                    value_66 = None
                                value_70 = local_t2p_l35_b2aa569bbd_2.get()
                                if value_65 is not None:
                                    raise value_65
                                value_66._cell(5).value = value_70
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l34_ff37ecc8ca_1.get()
                                value_72 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                value_73 = value_71 == value_72
                                if value_73:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l36_817f2a98e4_10
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l35_b2aa569bbd_2.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_75, value_77)
                                else:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l36_817f2a98e4_10
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l35_b2aa569bbd_2.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_80, value_82)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l36_817f2a98e4_10
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_85)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46 = False
def fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46"
    global _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46, unit_8bbb157562b1, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l39_f5e4bdac94_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = 0.0
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                local_t2p_l42_cf6373f4d7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l39_f5e4bdac94_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc.get()
                if value_12 is not None:
                    raise value_12
                value_13._cell(2).value = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l42_cf6373f4d7_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        return value_22(value_24, value_26)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4), (state, capture0, capture1,))
                value_27 = _roots.keep(value_22(value_19, value_21))
                local_t2p_l43_afdf41e8b9_27 = value_27
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l40_8779ef86a9_1.get()
                value_30 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_31 = value_29 != value_30
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l43_afdf41e8b9_27
                        value_33 = local_t2p_l40_8779ef86a9_1.get()
                        value_34 = local_t2p_l41_2e65edf862_2.get()
                        _stmt_stack[-1].append(value_34)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_35 = value_32.invoke(value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = None
                try:
                    value_38 = local_t2p_l42_cf6373f4d7_10
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                if value_36 is not None:
                    raise value_36
                value_37._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l43_afdf41e8b9_27
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = value_46.clone() if value_46 is not None else None
                        value_48 = _Cell(value_47)
                        return value_45(value_48)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a), (state, capture0,))
                value_49 = _roots.keep(value_45(value_44))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_41, value_42, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l44_98e87f3811_51 = value_51
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = _Cell("")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(1.0)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l43_afdf41e8b9_27
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = value_62.clone() if value_62 is not None else None
                        value_64 = _Cell(value_63)
                        return value_59(value_61, value_64)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935), (state, capture0, capture1,))
                value_65 = _roots.keep(value_59(value_56, value_58))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_53, value_54, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l45_43479e4ff3_67 = value_67
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l41_2e65edf862_2.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l44_98e87f3811_51
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l45_43479e4ff3_67
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_72, value_74, value_76)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_70:
                        if value_70.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l46_1d7e83e9bb_77 = _roots.bind(_Cell(value_70.value))
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l43_afdf41e8b9_27
                                    value_80 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_81 = local_t2p_l46_1d7e83e9bb_77.get()
                                    _stmt_stack[-1].append(value_81)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_79.invoke(value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_70:
                    value_69 = value_70
                if not isinstance(value_69, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_69):
                            pass
                    except BaseException as value_70:
                        value_69 = value_70
                if value_69 is not None:
                    raise value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1 = False
def fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1"
    global _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                value_7 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                value_8 = value_6 == value_7
                if value_8:
                    with _roots.heap.scope_context:
                        try:
                            value_9 = None
                            try:
                                value_11 = local_t2p_l47_e24738c294_0.get()
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                value_10 = value_12
                            except PortableFault as value_13:
                                value_9 = value_13
                                value_10 = None
                            value_14 = state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc.get()
                            if value_9 is not None:
                                raise value_9
                            value_10._cell(2).value = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_15 = local_t2p_l47_e24738c294_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = 0.0
                            if math.isnan(value_19):
                                value_19 = 0
                            elif math.isinf(value_19):
                                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                            else:
                                value_19 = int(value_19)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            if value_20 < 0 or value_20 >= len(value_18.cells):
                                raise PortableFault(1, None)
                            value_21 = value_18.cells[value_20].get()
                            local_t2p_l50_a93244f920_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l50_a93244f920_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_23 = None
                            try:
                                value_25 = local_t2p_l50_a93244f920_21
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_24 = value_26
                            except PortableFault as value_27:
                                value_23 = value_27
                                value_24 = None
                            if value_23 is not None:
                                raise value_23
                            value_24._cell(7).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l50_a93244f920_21
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_29)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l48_6e13c3f6c3_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l49_dfa465f779_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_32, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e = False
def fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2):
    "Generated function: fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e"
    global _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e, unit_276a81d31fb4, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l52_4223434bf1_1.get()
                value_5 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_6 = value_4 == value_5
                if value_6:
                    value_7 = "next"
                else:
                    value_8 = local_t2p_l52_4223434bf1_1.get()
                    value_9 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                    value_10 = value_8 == value_9
                    if value_10:
                        value_11 = "return"
                    else:
                        value_11 = "throw"
                    value_7 = value_11
                local_t2p_l54_0591951947_11 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_13)
                local_t2p_l55_88de113ff7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 != 7
                value_18 = value_17
                if not value_17:
                    value_19 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l51_495981ac44_0.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20.tag != 7:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    _stmt_stack[-1].append(value_21)
                    if not isinstance(value_19, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_19.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                    value_22 = id(value_21) in value_19.entries
                    value_23 = not (value_22)
                    value_18 = value_23
                if value_18:
                    with _roots.heap.statement_context:
                        value_24 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = _Cell("[AsyncGenerator]")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l54_0591951947_11
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l51_495981ac44_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_26, value_28, value_30)
                                    _stmt_stack[-1].append(value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_25:
                                if value_25.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l56_3eec12e389_31 = _roots.bind(_Cell(value_25.value))
                                        with _roots.heap.statement_context:
                                            value_33 = local_t2p_l55_88de113ff7_13
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_37)
                                            state._heap.poll()
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            def value_39():
                                                nonlocal local_t2p_l54_0591951947_11
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_40 = local_t2p_l56_3eec12e389_31.get()
                                                        value_41 = _Cell(value_40)
                                                        value_42 = _Vector([value_41], 1)
                                                        local_t2p_l57_b6d032597d_42 = _roots.bind(_Cell(value_42))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_44 = _roots.keep(local_t2p_l57_b6d032597d_42)
                                                    value_45 = value_44
                                                return value_45
                                            value_46 = _roots.keep(value_39())
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_36, value_38, value_47)
                                            _stmt_stack[-1].append(value_48)
                                else:
                                    raise
                        except BaseException as value_25:
                            value_24 = value_25
                        if not isinstance(value_24, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_24):
                                    pass
                            except BaseException as value_25:
                                value_24 = value_25
                        if value_24 is not None:
                            raise value_24
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l55_88de113ff7_13
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                        _stmt_stack[-1].append(value_51)
                        raise _Return(value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_53)
                if value_53.tag != 7:
                    raise PortableFault(1, None)
                value_54 = value_53._read(0)
                _stmt_stack[-1].append(value_54)
                value_55 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.get()
                _stmt_stack[-1].append(value_55)
                if not isinstance(value_52, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_52.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
                value_56 = _roots.keep(value_52.entries.get(id(value_54)))
                if value_56 is None:
                    value_57 = value_55
                else:
                    value_57 = value_56[1]
                value_58 = _roots.keep(value_57)
                local_t2p_l58_6c79e4146d_58 = value_58
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l52_4223434bf1_1.get()
                value_61 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_62 = value_60 == value_61
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l58_6c79e4146d_58
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                    value_67 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                    value_68 = value_66 == value_67
                    value_63 = value_68
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l55_88de113ff7_13
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_73)
                        state._heap.poll()
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(True)
                        _stmt_stack[-1].append(value_75)
                        value_76 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_70, value_72, value_74, value_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l55_88de113ff7_13
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                        _stmt_stack[-1].append(value_79)
                        raise _Return(value_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l52_4223434bf1_1.get()
                value_81 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_82 = value_80 == value_81
                if value_82:
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l58_6c79e4146d_58
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                        value_86 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        value_87 = value_85 == value_86
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l58_6c79e4146d_58
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, value_89)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l58_6c79e4146d_58
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                        value_94 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        value_95 = value_93 == value_94
                        if value_95:
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l55_88de113ff7_13
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_100)
                                state._heap.poll()
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                with _roots.heap.scope_context:
                                    try:
                                        value_102 = local_t2p_l53_5fc9cb59f5_2.get()
                                        value_103 = _Cell(value_102)
                                        value_104 = _Vector([value_103], 1)
                                        local_t2p_l59_1390630493_104 = _roots.bind(_Cell(value_104))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_106 = _roots.keep(local_t2p_l59_1390630493_104)
                                    value_107 = value_106
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_99, value_101, value_108)
                                _stmt_stack[-1].append(value_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l55_88de113ff7_13
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                                _stmt_stack[-1].append(value_112)
                                raise _Return(value_112)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l58_6c79e4146d_58
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _stmt_stack[-1].append(value_114)
                value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                _stmt_stack[-1].append(value_115)
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                with _roots.heap.scope_context:
                    try:
                        value_117 = local_t2p_l52_4223434bf1_1.get()
                        value_118 = local_t2p_l53_5fc9cb59f5_2.get()
                        value_119 = local_t2p_l55_88de113ff7_13
                        value_120 = Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(value_117, value_118, value_119)
                        local_t2p_l60_9f8a8b22eb_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l60_9f8a8b22eb_120)
                    value_123 = value_122
                value_124 = value_116.capacity
                try:
                    value_116.cells.append(_Cell(value_123))
                    value_125 = len(value_116.cells)
                    value_116.capacity = value_124 if value_125 <= value_124 else max(value_125, max(1, value_124 * 2))
                    if value_116.capacity != value_124:
                        value_116.owner = object()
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
                value_126 = local_t2p_l52_4223434bf1_1.get()
                value_127 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_128 = value_126 == value_127
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l58_6c79e4146d_58
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    _stmt_stack[-1].append(value_131)
                    value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                    value_133 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                    value_134 = value_132 == value_133
                    value_135 = value_134
                    if not value_134:
                        value_136 = local_t2p_l58_6c79e4146d_58
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = (value_137._fields[2].get() if value_137._addressed & (1 << 2) else value_137._fields[2])
                        value_139 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        value_140 = value_138 == value_139
                        value_135 = value_140
                    value_129 = value_135
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l58_6c79e4146d_58
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, value_142)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l58_6c79e4146d_58
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
                        value_147 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        value_148 = value_146 == value_147
                        value_149 = value_148
                        if not value_148:
                            value_150 = local_t2p_l58_6c79e4146d_58
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150.get()
                            _stmt_stack[-1].append(value_151)
                            value_152 = (value_151._fields[2].get() if value_151._addressed & (1 << 2) else value_151._fields[2])
                            value_153 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.get()
                            value_154 = value_152 == value_153
                            value_149 = value_154
                        if value_149:
                            _stmt_stack.append([])
                            try:
                                value_155 = local_t2p_l58_6c79e4146d_58
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l52_4223434bf1_1.get()
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l53_5fc9cb59f5_2.get()
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, value_156, value_158, value_160)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_162 = local_t2p_l55_88de113ff7_13
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                _stmt_stack[-1].append(value_164)
                raise _Return(value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee = False
def fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1):
    "Generated function: fn_t2p_rt_async_generator_ts_next_8716____2190e227ee"
    global _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l61_2f58a2b6a6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_4, value_6, value_11)
                _stmt_stack[-1].append(value_12)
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

_linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = False
def fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1):
    "Generated function: fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a"
    global _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l64_adcd6ff785_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_4, value_6, value_11)
                _stmt_stack[-1].append(value_12)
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

_linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = False
def fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1):
    "Generated function: fn_t2p_rt_async_generator_ts_fail_8926____85334f569e"
    global _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l66_5e235f308e_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_4, value_6, value_11)
                _stmt_stack[-1].append(value_12)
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

def fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1):
    "Generated function: fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l67_c324e1f797_0.get()
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, _leaf_result))

_linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = False
def fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l69_b7c6e616fa_11 = value_11
                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l69_b7c6e616fa_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("[Symbol.asyncIterator]")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_20()
                    return _Function(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_14, value_17, value_24, value_25, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l69_b7c6e616fa_11
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("AsyncIterator.prototype")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_30, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l69_b7c6e616fa_11
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_34)
                _stmt_stack[-1].append(value_35)
                state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value = value_35
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l70_df915044d4_9 = value_9
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l70_df915044d4_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l71_410ee583b3_13 = value_13
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l71_410ee583b3_13
                state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l72_8a8b358134_17 = value_17
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l70_df915044d4_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("constructor")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l72_8a8b358134_17
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_20, value_21, value_23, value_24, value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l70_df915044d4_9
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("next")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("next")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                def value_33():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_33()
                    return _Function(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee), (state, ))
                value_34 = _roots.keep(value_33())
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_31, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_29, value_30, value_37, value_38, value_39, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l70_df915044d4_9
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("return")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("return")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(1.0)
                _stmt_stack[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_47()
                    return _Function(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_45, value_46, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_43, value_44, value_51, value_52, value_53, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l70_df915044d4_9
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("throw")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("throw")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(1.0)
                _stmt_stack[-1].append(value_60)
                def value_61():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_61()
                    return _Function(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_59, value_60, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_57, value_58, value_65, value_66, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l70_df915044d4_9
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("AsyncGenerator.prototype")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_71, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l72_8a8b358134_17
                value_75 = value_74.tag
                value_76 = value_75 == 7
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l72_8a8b358134_17
                        if value_77.tag != 7:
                            raise PortableFault(1, None)
                        value_78 = value_77._read(0)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("prototype")
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l71_410ee583b3_13
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(False)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(False)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(True)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_79, value_80, value_82, value_83, value_84, value_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l71_410ee583b3_13
                _roots.operands[0].append(value_87)
                return value_87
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474 = True
    with state._heap.frame(state, (local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l73_0c46b7f83c_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l74_dfd2936577_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l75_8904cfc5f1_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l76_7abea40ec6_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = value_16.clone() if value_16 is not None else None
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l77_93acd82ba8_21 = value_21
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l77_93acd82ba8_21
                value_24 = value_23.tag
                value_25 = value_24 != 7
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        state._heap.poll()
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
                value_27 = None
                try:
                    value_29 = local_t2p_l77_93acd82ba8_21
                    if value_29.tag != 7:
                        raise PortableFault(1, None)
                    value_30 = value_29._read(0)
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_28 = value_31
                except PortableFault as value_32:
                    value_27 = value_32
                    value_28 = None
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_33)
                _stmt_stack[-1].append(value_34)
                if value_27 is not None:
                    raise value_27
                value_28._cell(0).value = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_36, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l78_74f2c69a00_41 = value_41
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l77_93acd82ba8_21
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l78_74f2c69a00_41
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_45, value_46, value_48, value_49, value_50, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l77_93acd82ba8_21
                if value_53.tag != 7:
                    raise PortableFault(1, None)
                value_54 = value_53._read(0)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("AsyncGeneratorFunction.instance")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l77_93acd82ba8_21
                _roots.operands[0].append(value_58)
                return value_58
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06 = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l80_57d75c6e32_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l81_ac80d6242e_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l83_8862fa430a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l83_8862fa430a_9
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l82_620cd159b2_3.get()
                if value_11 is not None:
                    raise value_11
                value_12._cell(4).value = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l83_8862fa430a_9
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l83_8862fa430a_9
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_23, value_25)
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l87_b8501ed3b0_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l87_b8501ed3b0_4)
                    value_7 = value_6
                local_t2p_l88_53a4f681e3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[12].get() if value_10._addressed & (1 << 12) else value_10._fields[12])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l88_53a4f681e3_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = value_12.capacity
                try:
                    value_12.cells.append(_Cell(value_18))
                    value_20 = len(value_12.cells)
                    value_12.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                    if value_12.capacity != value_19:
                        value_12.owner = object()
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
                value_21 = None
                try:
                    value_23 = local_t2p_l85_d19e62c43f_1.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                value_26 = local_t2p_l86_e42fdd540d_2.get()
                if value_21 is not None:
                    raise value_21
                value_22._cell(4).value = value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l88_53a4f681e3_7
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_34 > 0.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l88_53a4f681e3_7
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = 0.0
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        if value_39 < 0 or value_39 >= len(value_37.cells):
                            raise PortableFault(1, None)
                        value_40 = value_37.cells[value_39].get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_41)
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
                value_43 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[8].get() if value_44._addressed & (1 << 8) else value_44._fields[8])
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: async generator completed during parameter initialization")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = (value_49._fields[12].get() if value_49._addressed & (1 << 12) else value_49._fields[12])
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = value_53 > 0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[12].get() if value_56._addressed & (1 << 12) else value_56._fields[12])
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = (value_59._fields[12].get() if value_59._addressed & (1 << 12) else value_59._fields[12])
                        _stmt_stack[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = len(value_61.cells)
                        value_63 = int(value_62) & ((1 << 64) - 1)
                        value_64 = value_63 - 1
                        value_65 = int(value_64) & ((1 << 64) - 1)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_66 = value_57.get()
                        _stmt_stack[-1].append(value_66)
                        if value_65 < 0 or value_65 > len(value_66.cells):
                            raise PortableFault(1, None)
                        for value_67 in value_66.cells[value_65:]:
                            value_67.clear()
                        del value_66.cells[value_65:]
                    except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l85_d19e62c43f_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_69, value_71)
                _stmt_stack[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = False
def fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1):
    "Generated function: fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c"
    global _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l91_73f9084c56_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l91_73f9084c56_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l90_7eadb0def4_1.get()
                                value_8 = _Cell(value_7)
                                value_9 = _Vector([value_8], 1)
                                local_t2p_l92_887e886a3b_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l92_887e886a3b_9)
                            value_12 = value_11
                        value_13 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l93_bae8f70828_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l93_bae8f70828_14)
                            value_17 = value_16
                        value_18 = _roots.keep(Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_6, value_12, value_13, value_17, 0.0))
                        local_t2p_l94_457d2acd90_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l94_457d2acd90_18)
                    value_21 = value_20
                local_t2p_l95_83189293b8_21 = value_21
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[12].get() if value_24._addressed & (1 << 12) else value_24._fields[12])
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l95_83189293b8_21
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_32))
                    value_34 = len(value_26.cells)
                    value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_26.capacity != value_33:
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
            _stmt_stack.append([])
            try:
                value_35 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l95_83189293b8_21
                if not isinstance(value_35, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_35.check(state._heap, value_36, 1, "t2p: invalid weak-table handle")
                value_35.set_entry(value_36, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("prototype")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l96_15cb31a92e_41 = value_41
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l96_15cb31a92e_41
                value_44 = value_43.tag
                value_45 = value_44 == 7
                if value_45:
                    value_47 = local_t2p_l96_15cb31a92e_41
                    value_46 = value_47
                else:
                    value_48 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state)
                    _stmt_stack[-1].append(value_48)
                    value_46 = value_48
                local_t2p_l97_710aa6b62f_48 = value_46
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l97_710aa6b62f_48
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(25, [])
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_51, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l98_fb80d8a83a_54 = value_54
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l98_fb80d8a83a_54
                value_58 = local_t2p_l95_83189293b8_21
                if not isinstance(value_56, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_56.check(state._heap, value_57, 1, "t2p: invalid weak-table handle")
                value_56.set_entry(value_57, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l98_fb80d8a83a_54
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l102_cfdbf1cea5_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l102_cfdbf1cea5_9.get()
                value_12 = value_11.tag
                value_13 = value_12 == 1
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l102_cfdbf1cea5_9.get()
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_14 = value_17
                local_t2p_l103_c6600a5705_17 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l103_c6600a5705_17
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l100_b145b592de_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("iterator")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l102_cfdbf1cea5_9.value = value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l102_cfdbf1cea5_9.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l104_7e36effbcb_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l104_7e36effbcb_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_27, value_29, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l105_94afa48e74_35 = value_35
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l105_94afa48e74_35
                value_38 = value_37.tag
                value_39 = value_38 != 7
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l103_c6600a5705_17
                        if value_40:
                            value_41 = "Result of the Symbol.iterator method is not an object"
                        else:
                            value_41 = "Result of the Symbol.asyncIterator method is not an object"
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_42)
                        _stmt_stack[-1].append(value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l103_c6600a5705_17
                        value_45 = local_t2p_l105_94afa48e74_35
                        value_46 = local_t2p_l105_94afa48e74_35
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("next")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l101_11840e347f_2.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _roots.keep(Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(value_44, value_45, value_49, value_50))
                        local_t2p_l106_ce297db04e_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l106_ce297db04e_51)
                    value_54 = value_53
                local_t2p_l107_4e12ac27c8_54 = value_54
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l107_4e12ac27c8_54
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_62)
                state._heap.poll()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_57, value_59, value_61, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56 = False
def fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56"
    global _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56 = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                local_t2p_l112_d2555c70f0_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l110_ea352cdc7a_2.get()
                        value_11 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_12 = value_10 == value_11
                        if value_12:
                            value_13 = "next"
                        else:
                            value_14 = local_t2p_l110_ea352cdc7a_2.get()
                            value_15 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                            value_16 = value_14 == value_15
                            if value_16:
                                value_17 = "throw"
                            else:
                                value_17 = "return"
                            value_13 = value_17
                        local_t2p_l113_2af19f2002_17 = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l109_9cb708f1bd_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l109_9cb708f1bd_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l113_2af19f2002_17
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        with _roots.heap.scope_context:
                            try:
                                value_29 = local_t2p_l111_90fcc95819_3.get()
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_30], 1)
                                local_t2p_l114_c1b047f1d0_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l114_c1b047f1d0_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_22, value_26, value_28, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l112_d2555c70f0_5.value = value_36
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l109_9cb708f1bd_1.get()
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                            local_t2p_l115_7d3eede67d_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_41 = local_t2p_l110_ea352cdc7a_2.get()
                            value_42 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                            value_43 = value_41 != value_42
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l109_9cb708f1bd_1.get()
                                    _stmt_stack[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l110_ea352cdc7a_2.get()
                                    value_49 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_50 = value_48 == value_49
                                    if value_50:
                                        value_51 = "throw"
                                    else:
                                        value_51 = "return"
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    local_t2p_l115_7d3eede67d_39.value = value_53
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l115_7d3eede67d_39.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = value_54.tag
                                    value_56 = value_55 == 0
                                    value_57 = value_56
                                    if not value_56:
                                        value_58 = local_t2p_l115_7d3eede67d_39.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = value_58.tag
                                        value_60 = value_59 == 1
                                        value_57 = value_60
                                    if value_57:
                                        def value_61():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_62 = local_t2p_l110_ea352cdc7a_2.get()
                                                    value_63 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                                                    value_64 = value_62 == value_63
                                                    if value_64:
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l108_d9cd7b3475_0.get()
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = local_t2p_l111_90fcc95819_3.get()
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = _Cell(value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_66, value_68)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_70 = local_t2p_l109_9cb708f1bd_1.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell("return")
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    local_t2p_l116_1b5eaeac14_75 = value_75
                                                    _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_75)
                                                try:
                                                    local_t2p_l117_eddef7ff3e_76 = "The iterator does not provide a 'throw' method."
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_78 = local_t2p_l116_1b5eaeac14_75
                                                    value_79 = value_78.tag
                                                    value_80 = value_79 == 1
                                                    value_81 = value_80
                                                    if not value_80:
                                                        value_82 = local_t2p_l116_1b5eaeac14_75
                                                        value_83 = value_82.tag
                                                        value_84 = value_83 == 0
                                                        value_81 = value_84
                                                    if value_81:
                                                        with _roots.heap.statement_context:
                                                            value_85 = local_t2p_l117_eddef7ff3e_76
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_88 = local_t2p_l116_1b5eaeac14_75
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = local_t2p_l109_9cb708f1bd_1.get()
                                                    _stmt_stack[-1].append(value_90)
                                                    if value_90 is None:
                                                        raise PortableFault(1, None)
                                                    value_91 = value_90.get()
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _Cell(value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_94 = _Vector([], 0)
                                                            local_t2p_l118_0f6ac37989_94 = _roots.bind(_Cell(value_94))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_96 = _roots.keep(local_t2p_l118_0f6ac37989_94)
                                                        value_97 = value_96
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_89, value_93, value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    local_t2p_l119_ee62bc8e3f_99 = value_99
                                                    _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_99)
                                                with _roots.heap.statement_context:
                                                    value_101 = local_t2p_l108_d9cd7b3475_0.get()
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = local_t2p_l119_ee62bc8e3f_99
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = local_t2p_l117_eddef7ff3e_76
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    def value_107(capture0):
                                                        def invoke(argument1):
                                                            return fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, capture0, _Cell(argument1))
                                                        def clone():
                                                            value_108 = capture0.get()
                                                            value_109 = _Cell(value_108)
                                                            return value_107(value_109)
                                                        return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c), (state, capture0,))
                                                    value_110 = _roots.keep(value_107(value_106))
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_102, value_104, value_111)
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(None)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_61()
                                    else:
                                        pass
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l115_7d3eede67d_39.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l109_9cb708f1bd_1.get()
                            _stmt_stack[-1].append(value_115)
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            with _roots.heap.scope_context:
                                try:
                                    value_119 = local_t2p_l111_90fcc95819_3.get()
                                    value_120 = _Cell(value_119)
                                    value_121 = _Vector([value_120], 1)
                                    local_t2p_l120_83e9545801_121 = _roots.bind(_Cell(value_121))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = _roots.keep(local_t2p_l120_83e9545801_121)
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_114, value_118, value_125)
                            _stmt_stack[-1].append(value_126)
                            local_t2p_l112_d2555c70f0_5.value = value_126
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l112_d2555c70f0_5.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l110_ea352cdc7a_2.get()
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                def value_135(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_136 = capture0.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture1.get()
                        value_139 = _Cell(value_138)
                        return value_135(value_137, value_139)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c), (state, capture0, capture1,))
                value_140 = _roots.keep(value_135(value_132, value_134))
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_128, value_130, value_141)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e, unit_232313f05355
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_5)
                if not isinstance(value_4, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_4.check(state._heap, value_5, 1, "t2p: invalid weak-table handle")
                value_6 = id(value_5) in value_4.entries
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: async generator yield lost its owner")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_8)
                        _stmt_stack[-1].append(value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.get()
                _stmt_stack[-1].append(value_12)
                if not isinstance(value_10, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_10.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                value_13 = _roots.keep(value_10.entries.get(id(value_11)))
                if value_13 is None:
                    value_14 = value_12
                else:
                    value_14 = value_13[1]
                value_15 = _roots.keep(value_14)
                local_t2p_l124_90f030d837_15 = value_15
                _roots.scopes[-1].append(local_t2p_l124_90f030d837_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l124_90f030d837_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_18, value_20, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = None
                try:
                    value_27 = local_t2p_l121_e79894b9e9_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l123_b768544202_2.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(4).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l124_90f030d837_15
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_32)
                value_34 = value_33 > 0.0
                if value_34:
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l124_90f030d837_15
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = local_t2p_l124_90f030d837_15
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                            value_42 = value_41
                            if math.isnan(value_42):
                                value_42 = 0
                            elif math.isinf(value_42):
                                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                            else:
                                value_42 = int(value_42)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            if value_43 < 0 or value_43 >= len(value_38.cells):
                                raise PortableFault(1, None)
                            value_44 = value_38.cells[value_43].get()
                            local_t2p_l125_dfc203f750_44 = value_44
                            _roots.scopes[-1].append(local_t2p_l125_dfc203f750_44)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l124_90f030d837_15
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l125_dfc203f750_44
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l125_dfc203f750_44
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_47, value_51, value_55)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_57 = None
                try:
                    value_59 = local_t2p_l121_e79894b9e9_0.get()
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    value_58 = value_60
                except PortableFault as value_61:
                    value_57 = value_61
                    value_58 = None
                value_62 = local_t2p_l122_6062ad4e09_1.get()
                if value_57 is not None:
                    raise value_57
                value_58._cell(5).value = value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_63 = None
                try:
                    value_65 = local_t2p_l121_e79894b9e9_0.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                if value_63 is not None:
                    raise value_63
                value_64._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l124_90f030d837_15
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                value_73 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.get()
                if value_68 is not None:
                    raise value_68
                value_69._cell(2).value = value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = True
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l126_a538c967b7_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.get()
                if value_4 is not None:
                    raise value_4
                value_5._cell(2).value = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l126_a538c967b7_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l128_3a025aedb1_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_11, value_13, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l126_a538c967b7_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                state._heap.poll()
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10 = True
    with state._heap.frame(state, (local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l129_56603719a4_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.get()
                if value_4 is not None:
                    raise value_4
                value_5._cell(2).value = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l129_56603719a4_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l131_8161343142_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_11, value_13, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l129_56603719a4_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                state._heap.poll()
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa"
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l135_096085a258_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l134_a802cd0be7_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l132_5f21fb8a24_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l133_93c8fd8dd5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_6, value_8, value_10, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070 = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l137_81d478ef98_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l138_ca7e7b6362_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, value_5, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4"
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l140_e536a2cffc_1.get()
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
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l141_870182163f_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l142_7614050236_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, capture0, capture1, capture2)
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture2.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        return value_16(value_18, value_20, value_23)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_16(value_11, value_13, value_15))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_25 = value_9.invoke(value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_6 = local_t2p_l145_0cd52f4c23_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_10 = value_4.invoke(value_5, value_9)
                _stmt_stack[-1].append(value_10)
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935 = True
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 > 0.0
                if value_13:
                    value_15 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                    value_14 = value_15
                else:
                    value_16 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                    value_14 = value_16
                value_17 = local_t2p_l149_a3697c3e83_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_21 = value_5.invoke(value_14, value_20)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c"
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l153_32630c5be0_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638"
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l156_cfe87aebb9_1.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l155_a896252f35_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l157_50fb04dc1b_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = value_6.capacity
                        try:
                            value_6.cells.append(_Cell(value_7))
                            value_9 = len(value_6.cells)
                            value_6.capacity = value_8 if value_9 <= value_8 else max(value_9, max(1, value_8 * 2))
                            if value_6.capacity != value_8:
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340"
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l158_d72a5b5a82_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b.get()
                if value_4 is not None:
                    raise value_4
                value_5._cell(2).value = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l159_6525af1b89_1.get()
                if value_12:
                    value_14 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                    value_13 = value_14
                else:
                    value_15 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                    value_13 = value_15
                value_16 = _Cell(value_13)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l160_dba3228c45_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_11, value_16, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, unit_232313f05355, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l162_8080691cd2_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l162_8080691cd2_1.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_11)
                        value_13 = "Iterator result " + value_12
                        value_14 = value_13 + " is not an object"
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l161_56399994a4_0.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_18)
                        _stmt_stack[-1].append(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l165_e9f40e69ab_2.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                local_t2p_l166_17780fbaaa_6 = value_6
                _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l166_17780fbaaa_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l166_17780fbaaa_6
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_12)
                        value_14 = "Iterator result " + value_13
                        value_15 = value_14 + " is not an object"
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l166_17780fbaaa_6
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("done")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                local_t2p_l167_539316a31d_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l166_17780fbaaa_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("value")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l168_b0cb593167_28 = value_28
                _roots.scopes[-1].append(local_t2p_l168_b0cb593167_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l167_539316a31d_23
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l164_eedf7b2887_1.get()
                        value_32 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                        value_33 = value_31 == value_32
                        if value_33:
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l165_e9f40e69ab_2.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l168_b0cb593167_28
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_35, value_37)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_39 = None
                                try:
                                    value_41 = local_t2p_l165_e9f40e69ab_2.get()
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_40 = value_42
                                except PortableFault as value_43:
                                    value_39 = value_43
                                    value_40 = None
                                value_44 = local_t2p_l168_b0cb593167_28
                                if value_39 is not None:
                                    raise value_39
                                value_40._cell(5).value = value_44
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_45 = None
                                try:
                                    value_47 = local_t2p_l165_e9f40e69ab_2.get()
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    value_46 = value_48
                                except PortableFault as value_49:
                                    value_45 = value_49
                                    value_46 = None
                                value_50 = local_t2p_l163_2b47db7f96_0.get()
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                                if value_45 is not None:
                                    raise value_45
                                value_46._cell(4).value = value_52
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
                value_53 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l165_e9f40e69ab_2.get()
                _stmt_stack[-1].append(value_54)
                value_55 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.get()
                _stmt_stack[-1].append(value_55)
                if not isinstance(value_53, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_53.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
                value_56 = _roots.keep(value_53.entries.get(id(value_54)))
                if value_56 is None:
                    value_57 = value_55
                else:
                    value_57 = value_56[1]
                value_58 = _roots.keep(value_57)
                local_t2p_l169_cfb1510321_58 = value_58
                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l169_cfb1510321_58
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_66 == 0.0
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = _Cell("t2p: async yield* lost its generator")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_68)
                        _stmt_stack[-1].append(value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l169_cfb1510321_58
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_74)
                value_75 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_74))
                    value_76 = len(value_73.cells)
                    value_73.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_73.capacity != value_75:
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
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l165_e9f40e69ab_2.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l168_b0cb593167_28
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, value_78, value_80, value_84)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 2.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 3.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 4.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 2.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a(state):
    "Generated function: fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a"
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

def fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039(state):
    "Generated function: fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039"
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

def fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18(state):
    "Generated function: fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l1_135d58562b_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l1_135d58562b_5)
                            value_8 = value_7
                        value_9 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l2_2f5406a576_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l2_2f5406a576_10)
                            value_13 = value_12
                        value_14 = _roots.keep(Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_4, value_8, value_9, value_13, 0.0))
                        local_t2p_l3_4724bf89c3_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3_4724bf89c3_14)
                    value_17 = value_16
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029 = False
def fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029(state):
    "Generated function: fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029"
    global _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8 = False
def fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8(state):
    "Generated function: fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8"
    global _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
