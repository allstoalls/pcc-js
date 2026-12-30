# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663631373337393665363335663637363536653635373236313734366637323566373437335f7334313733373936653633343736353665363537323631373436663732353236353731373536353733373435663331333333393335"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663631373337393665363335663637363536653635373236313734366637323566373437335f733434363536633635363736313734363536343439373436353732363137343666373235663331333733323332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663631373337393665363335663637363536653635373236313734366637323566373437335f73343137333739366536333437363536653635373236313734366637323533373436313734363535663331333833333336"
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
def fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, local_t2p_l4968_ba26ea756f_0, local_t2p_l4969_2122209352_1):
    "Generated function: fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507"
    global _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507 = True
    with state._heap.frame(state, (local_t2p_l4968_ba26ea756f_0, local_t2p_l4969_2122209352_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l4970_786444dcdf_3 = value_3
                _roots.scopes[-1].append(local_t2p_l4970_786444dcdf_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4970_786444dcdf_3
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4968_ba26ea756f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4970_786444dcdf_3
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4969_2122209352_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l4970_786444dcdf_3
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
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
def fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_settle_3065____1622931227"
    global _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227 = True
    with state._heap.frame(state, (local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4972_9678b4c25b_1.get()
                value_6 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_7 = value_5 == value_6
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4971_656114e1e7_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_13)
                        state._heap.poll()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        with _roots.heap.scope_context:
                            try:
                                value_15 = local_t2p_l4973_5ac391e602_2.get()
                                value_16 = _storage._copy_722c8d56560652(value_15, False)
                                value_17 = _Cell(value_16)
                                value_18 = _Vector([value_17], 1)
                                local_t2p_l4975_9bd5e57b26_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l4975_9bd5e57b26_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_14, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l4971_656114e1e7_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_29)
                        state._heap.poll()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l4973_5ac391e602_2.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l4974_010eda32a1_3.get()
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _roots.keep(_Vector([value_37], 1))
                                local_t2p_l4976_74bafde528_38 = _roots.bind(_Cell(value_38))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = _roots.keep(local_t2p_l4976_74bafde528_38)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_30, value_42)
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
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, local_t2p_l4977_b5e66d4efe_0) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4977_b5e66d4efe_0.get()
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
            value_9 = local_t2p_l4977_b5e66d4efe_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
            value_12 = value_8 - value_11
            _leaf_result = value_12
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4977_b5e66d4efe_0, _leaf_result))

def fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, local_t2p_l4978_6295989631_0, local_t2p_l4979_41f5800dbe_1, local_t2p_l4980_1dcee79976_2, local_t2p_l4981_9c05299ddb_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_completeStep_3_5302851592"
    with state._heap.frame(state, (local_t2p_l4978_6295989631_0, local_t2p_l4979_41f5800dbe_1, local_t2p_l4980_1dcee79976_2, local_t2p_l4981_9c05299ddb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4978_6295989631_0.get()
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
                value_9 = local_t2p_l4978_6295989631_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = local_t2p_l4978_6295989631_0.get()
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
                local_t2p_l4982_347124378a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l4982_347124378a_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l4978_6295989631_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l4978_6295989631_0.get()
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
                value_29 = local_t2p_l4978_6295989631_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                value_32 = local_t2p_l4978_6295989631_0.get()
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
                            value_42 = local_t2p_l4978_6295989631_0.get()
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
                                local_t2p_l4983_71f7452db8_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l4983_71f7452db8_45)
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
                            value_51 = local_t2p_l4978_6295989631_0.get()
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
                        value_54 = local_t2p_l4978_6295989631_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                        value_57 = value_56 >= 16.0
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l4978_6295989631_0.get()
                            _stmt_stack[-1].append(value_59)
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                            value_62 = value_61 * 2.0
                            value_63 = local_t2p_l4978_6295989631_0.get()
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
                                            local_t2p_l4984_0ab21c1248_71 = _roots.bind(_Cell(value_71))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_73 = _roots.keep(local_t2p_l4984_0ab21c1248_71)
                                        value_74 = value_73
                                    local_t2p_l4985_8f5132e604_74 = _roots.bind(_Cell(value_74))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_76 = local_t2p_l4978_6295989631_0.get()
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                        local_t2p_l4986_fbf36d5d91_78 = value_78
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_80 = local_t2p_l4986_fbf36d5d91_78
                                                value_81 = local_t2p_l4978_6295989631_0.get()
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
                                                    nonlocal local_t2p_l4986_fbf36d5d91_78
                                                    with _roots.heap.statement_context:
                                                        value_91 = local_t2p_l4985_8f5132e604_74.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = local_t2p_l4978_6295989631_0.get()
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
                                                        value_97 = local_t2p_l4986_fbf36d5d91_78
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
                                                    nonlocal local_t2p_l4986_fbf36d5d91_78
                                                    try:
                                                        value_104 = local_t2p_l4986_fbf36d5d91_78
                                                        value_105 = value_104 + 1.0
                                                        local_t2p_l4986_fbf36d5d91_78 = value_105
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
                                        value_108 = local_t2p_l4978_6295989631_0.get()
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        value_107 = value_109
                                    except PortableFault as value_110:
                                        value_106 = value_110
                                        value_107 = None
                                    value_111 = local_t2p_l4985_8f5132e604_74.get()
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
                                        value_114 = local_t2p_l4978_6295989631_0.get()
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
                value_117 = local_t2p_l4982_347124378a_18
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[2].get() if value_118._addressed & (1 << 2) else value_118._fields[2])
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l4979_41f5800dbe_1.get()
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l4980_1dcee79976_2.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _storage._copy_722c8d56560652(value_123, False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l4981_9c05299ddb_3.get()
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_120, value_122, value_125, value_127)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, local_t2p_l4987_a4d42c3c58_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b"
    with state._heap.frame(state, (local_t2p_l4987_a4d42c3c58_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l4987_a4d42c3c58_0.get()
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
                    value_10 = local_t2p_l4987_a4d42c3c58_0.get()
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
                        local_t2p_l4988_b2b8d4f60c_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l4988_b2b8d4f60c_13)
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
                    value_19 = local_t2p_l4987_a4d42c3c58_0.get()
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
                        local_t2p_l4989_b29631f5a9_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l4989_b29631f5a9_22)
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
def fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, local_t2p_l4990_71c915dc7b_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387"
    global _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387 = True
    with state._heap.frame(state, (local_t2p_l4990_71c915dc7b_0,)) as _roots:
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
                                value_3 = local_t2p_l4990_71c915dc7b_0.get()
                                _stmt_stack[-1].append(value_3)
                                value_4 = _Cell(value_3)
                                _stmt_stack[-1].append(value_4)
                                value_5 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_4)
                                value_6 = value_5 == 0.0
                                if value_6:
                                    _stmt_stack.append([])
                                    try:
                                        value_7 = local_t2p_l4990_71c915dc7b_0.get()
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
                                value_10 = local_t2p_l4990_71c915dc7b_0.get()
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = local_t2p_l4990_71c915dc7b_0.get()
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
                                local_t2p_l4991_f612db7398_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l4991_f612db7398_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l4991_f612db7398_19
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
                                        value_26 = local_t2p_l4990_71c915dc7b_0.get()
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
                                value_29 = local_t2p_l4990_71c915dc7b_0.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l4991_f612db7398_19
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l4991_f612db7398_19
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                value_38 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                value_39 = value_37 == value_38
                                if value_39:
                                    value_41 = local_t2p_l4991_f612db7398_19
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_40 = value_44
                                else:
                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_45)
                                    state._heap.poll()
                                    value_40 = value_45
                                value_46 = _Cell(value_40)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                value_48 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_30, value_34, value_46, value_47)
                            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, local_t2p_l4992_a54e8a09a6_0) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8"
    global _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8 = True
    with state._heap.frame(state, (local_t2p_l4992_a54e8a09a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l4992_a54e8a09a6_0.get()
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
                value_8 = local_t2p_l4992_a54e8a09a6_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = local_t2p_l4992_a54e8a09a6_0.get()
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
                local_t2p_l4993_c1ea911e88_17 = value_17
                _roots.scopes[-1].append(local_t2p_l4993_c1ea911e88_17)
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
                value_21 = local_t2p_l4992_a54e8a09a6_0.get()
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
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_19, value_20, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l4994_f9fa0f8469_28 = value_28
                _roots.scopes[-1].append(local_t2p_l4994_f9fa0f8469_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_32 = local_t2p_l4992_a54e8a09a6_0.get()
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
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l4995_e2fd13509d_39 = value_39
                _roots.scopes[-1].append(local_t2p_l4995_e2fd13509d_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_43 = local_t2p_l4993_c1ea911e88_17
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                            _stmt_stack[-1].append(value_45)
                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l4994_f9fa0f8469_28
                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l4995_e2fd13509d_39
                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_47, value_50, value_53)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_42.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4996_fe056ef140_54 = _roots.bind(_Cell(value_42.value))
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l4992_a54e8a09a6_0.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l4996_fe056ef140_54.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_57, value_59, value_62, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l4992_a54e8a09a6_0.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_66)
                                except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, local_t2p_l4997_8892c74011_0, local_t2p_l4998_4bced44001_1, local_t2p_l4999_18216b367d_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714"
    global _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714 = True
    with state._heap.frame(state, (local_t2p_l4997_8892c74011_0, local_t2p_l4998_4bced44001_1, local_t2p_l4999_18216b367d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l4997_8892c74011_0.get()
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
                local_t2p_l5000_4b60499d75_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5000_4b60499d75_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l5000_4b60499d75_10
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
                value_17 = local_t2p_l4997_8892c74011_0.get()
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
                            value_25 = local_t2p_l4997_8892c74011_0.get()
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
                            local_t2p_l5001_df877f9226_31 = value_31
                            _roots.scopes[-1].append(local_t2p_l5001_df877f9226_31)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = None
                            try:
                                value_35 = local_t2p_l4997_8892c74011_0.get()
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
                                    local_t2p_l5002_d499ec5f53_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = _roots.keep(local_t2p_l5002_d499ec5f53_38)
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
                                value_44 = local_t2p_l5000_4b60499d75_10
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            except PortableFault as value_46:
                                value_42 = value_46
                                value_43 = None
                            value_47 = local_t2p_l4998_4bced44001_1.get()
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l4999_18216b367d_2.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l5001_df877f9226_31
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            def value_54(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_55 = capture0.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = capture1.get()
                                    value_58 = _storage._copy_722c8d56560652(value_57, True)
                                    value_59 = _Cell(value_58)
                                    value_60 = capture2.get()
                                    value_61 = _Cell(value_60)
                                    return value_54(value_56, value_59, value_61)
                                return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa), (state, capture0, capture1, capture2,))
                            value_62 = _roots.keep(value_54(value_48, value_51, value_53))
                            if value_42 is not None:
                                raise value_42
                            value_43._cell(4).value = value_62
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_63 = local_t2p_l4998_4bced44001_1.get()
                        value_64 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_65 = value_63 == value_64
                        if value_65:
                            try:
                                value_66 = None
                                try:
                                    value_68 = local_t2p_l5000_4b60499d75_10
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    value_67 = value_69
                                except PortableFault as value_70:
                                    value_66 = value_70
                                    value_67 = None
                                value_71 = local_t2p_l4999_18216b367d_2.get()
                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                if value_66 is not None:
                                    raise value_66
                                value_67._cell(5).value = _storage._store_722c8d56560652(value_67._cell(5).value, value_72)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l4998_4bced44001_1.get()
                                value_74 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                value_75 = value_73 == value_74
                                if value_75:
                                    with _roots.heap.statement_context:
                                        value_76 = local_t2p_l5000_4b60499d75_10
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = local_t2p_l4999_18216b367d_2.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_77, value_80)
                                else:
                                    with _roots.heap.statement_context:
                                        value_82 = local_t2p_l5000_4b60499d75_10
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = local_t2p_l4999_18216b367d_2.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_83, value_86)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l5000_4b60499d75_10
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_89)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, local_t2p_l5003_fab849d378_0, local_t2p_l5004_4ebd239472_1, local_t2p_l5005_823c40f64e_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46"
    global _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46 = True
    with state._heap.frame(state, (local_t2p_l5003_fab849d378_0, local_t2p_l5004_4ebd239472_1, local_t2p_l5005_823c40f64e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l5003_fab849d378_0.get()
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
                local_t2p_l5006_6928824cb9_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5006_6928824cb9_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l5003_fab849d378_0.get()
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
                value_18 = local_t2p_l5003_fab849d378_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5006_6928824cb9_10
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
                local_t2p_l5007_d9cdfafe1f_27 = value_27
                _roots.scopes[-1].append(local_t2p_l5007_d9cdfafe1f_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l5004_4ebd239472_1.get()
                value_30 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_31 = value_29 != value_30
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l5007_d9cdfafe1f_27
                        value_33 = local_t2p_l5004_4ebd239472_1.get()
                        value_34 = local_t2p_l5005_823c40f64e_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_36 = value_32.invoke(value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_37 = None
                try:
                    value_39 = local_t2p_l5006_6928824cb9_10
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                if value_37 is not None:
                    raise value_37
                value_38._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = _Cell("")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(1.0)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5007_d9cdfafe1f_27
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = value_47.clone() if value_47 is not None else None
                        value_49 = _Cell(value_48)
                        return value_46(value_49)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a), (state, capture0,))
                value_50 = _roots.keep(value_46(value_45))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_42, value_43, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l5008_55e0f246c4_52 = value_52
                _roots.scopes[-1].append(local_t2p_l5008_55e0f246c4_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = _Cell("")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(1.0)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5003_fab849d378_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5007_d9cdfafe1f_27
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = value_63.clone() if value_63 is not None else None
                        value_65 = _Cell(value_64)
                        return value_60(value_62, value_65)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935), (state, capture0, capture1,))
                value_66 = _roots.keep(value_60(value_57, value_59))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_54, value_55, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l5009_ad4d669024_68 = value_68
                _roots.scopes[-1].append(local_t2p_l5009_ad4d669024_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_72 = local_t2p_l5005_823c40f64e_2.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _storage._copy_722c8d56560652(value_72, False)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l5008_55e0f246c4_52
                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l5009_ad4d669024_68
                            value_79 = _storage._copy_722c8d56560652(value_78, False)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_74, value_77, value_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_71:
                        if value_71.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l5010_0cf52266be_81 = _roots.bind(_Cell(value_71.value))
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l5007_d9cdfafe1f_27
                                    value_84 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_85 = local_t2p_l5010_0cf52266be_81.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                                    _stmt_stack[-1].append(value_86)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_83.invoke(value_84, value_86)
                                    _stmt_stack[-1].append(value_87)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_71:
                    value_70 = value_71
                if not isinstance(value_70, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_70):
                            pass
                    except BaseException as value_71:
                        value_70 = value_71
                if value_70 is not None:
                    raise value_70
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, local_t2p_l5011_2b5bc73e3e_0, local_t2p_l5012_227c044196_1, local_t2p_l5013_7840464934_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1"
    global _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1 = True
    with state._heap.frame(state, (local_t2p_l5011_2b5bc73e3e_0, local_t2p_l5012_227c044196_1, local_t2p_l5013_7840464934_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5011_2b5bc73e3e_0.get()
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
                                value_11 = local_t2p_l5011_2b5bc73e3e_0.get()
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
                            value_15 = local_t2p_l5011_2b5bc73e3e_0.get()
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
                            local_t2p_l5014_604d5779ed_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l5014_604d5779ed_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_23 = None
                            try:
                                value_25 = local_t2p_l5014_604d5779ed_21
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
                            value_28 = local_t2p_l5014_604d5779ed_21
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
                value_31 = local_t2p_l5011_2b5bc73e3e_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5012_227c044196_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5013_7840464934_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_32, value_34, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, local_t2p_l5015_6a75d70318_0, local_t2p_l5016_3a297eb75b_1, local_t2p_l5017_923756c6e0_2):
    "Generated function: fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e"
    global _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e, unit_276a81d31fb4, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e = True
    with state._heap.frame(state, (local_t2p_l5015_6a75d70318_0, local_t2p_l5016_3a297eb75b_1, local_t2p_l5017_923756c6e0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5016_3a297eb75b_1.get()
                value_5 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_6 = value_4 == value_5
                if value_6:
                    value_7 = "next"
                else:
                    value_8 = local_t2p_l5016_3a297eb75b_1.get()
                    value_9 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                    value_10 = value_8 == value_9
                    if value_10:
                        value_11 = "return"
                    else:
                        value_11 = "throw"
                    value_7 = value_11
                local_t2p_l5018_1419546973_11 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l5019_387df45591_13 = value_13
                _roots.scopes[-1].append(local_t2p_l5019_387df45591_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l5015_6a75d70318_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 != 7
                value_18 = value_17
                if not value_17:
                    value_19 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l5015_6a75d70318_0.get()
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
                                    value_27 = local_t2p_l5018_1419546973_11
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l5015_6a75d70318_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_26, value_28, value_31)
                                    _stmt_stack[-1].append(value_32)
                                except (_Return, _Thrown) as _stmt_error:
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
                                if value_25.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5020_62e908d2eb_32 = _roots.bind(_Cell(value_25.value))
                                        with _roots.heap.statement_context:
                                            value_34 = local_t2p_l5019_387df45591_13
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
                                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_39)
                                            state._heap.poll()
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            def value_41():
                                                nonlocal local_t2p_l5018_1419546973_11
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_42 = local_t2p_l5020_62e908d2eb_32.get()
                                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                                        value_44 = _Cell(value_43)
                                                        value_45 = _Vector([value_44], 1)
                                                        local_t2p_l5021_f36dc9c2ca_45 = _roots.bind(_Cell(value_45))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_47 = _roots.keep(local_t2p_l5021_f36dc9c2ca_45)
                                                    value_48 = value_47
                                                return value_48
                                            value_49 = _roots.keep(value_41())
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_38, value_40, value_50)
                                            _stmt_stack[-1].append(value_51)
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
                        value_52 = local_t2p_l5019_387df45591_13
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                        _stmt_stack[-1].append(value_54)
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        raise _Return(value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l5015_6a75d70318_0.get()
                _stmt_stack[-1].append(value_57)
                if value_57.tag != 7:
                    raise PortableFault(1, None)
                value_58 = value_57._read(0)
                _stmt_stack[-1].append(value_58)
                value_59 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.get()
                _stmt_stack[-1].append(value_59)
                if not isinstance(value_56, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_56.check(state._heap, value_58, 1, "t2p: invalid weak-table handle")
                value_60 = _roots.keep(value_56.entries.get(id(value_58)))
                if value_60 is None:
                    value_61 = value_59
                else:
                    value_61 = value_60[1]
                value_62 = _roots.keep(value_61)
                local_t2p_l5022_4a32c243d8_62 = value_62
                _roots.scopes[-1].append(local_t2p_l5022_4a32c243d8_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l5016_3a297eb75b_1.get()
                value_65 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_66 = value_64 == value_65
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l5022_4a32c243d8_62
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                    value_71 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                    value_72 = value_70 == value_71
                    value_67 = value_72
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l5019_387df45591_13
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_77)
                        state._heap.poll()
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(True)
                        _stmt_stack[-1].append(value_79)
                        value_80 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_74, value_76, value_78, value_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l5019_387df45591_13
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                        _stmt_stack[-1].append(value_83)
                        value_84 = _storage._copy_722c8d56560652(value_83, False)
                        _stmt_stack[-1].append(value_84)
                        raise _Return(value_84)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l5016_3a297eb75b_1.get()
                value_86 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_87 = value_85 == value_86
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l5022_4a32c243d8_62
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        value_91 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        value_92 = value_90 == value_91
                        if value_92:
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l5022_4a32c243d8_62
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, value_94)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_96 = local_t2p_l5022_4a32c243d8_62
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                        value_99 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        value_100 = value_98 == value_99
                        if value_100:
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l5019_387df45591_13
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                                _stmt_stack[-1].append(value_103)
                                value_104 = _storage._copy_722c8d56560652(value_103, False)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_106)
                                state._heap.poll()
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                with _roots.heap.scope_context:
                                    try:
                                        value_108 = local_t2p_l5017_923756c6e0_2.get()
                                        value_109 = _storage._copy_722c8d56560652(value_108, False)
                                        value_110 = _Cell(value_109)
                                        value_111 = _Vector([value_110], 1)
                                        local_t2p_l5023_e2c822e797_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_113 = _roots.keep(local_t2p_l5023_e2c822e797_111)
                                    value_114 = value_113
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_105, value_107, value_115)
                                _stmt_stack[-1].append(value_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l5019_387df45591_13
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                _stmt_stack[-1].append(value_119)
                                value_120 = _storage._copy_722c8d56560652(value_119, False)
                                _stmt_stack[-1].append(value_120)
                                raise _Return(value_120)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_121 = local_t2p_l5022_4a32c243d8_62
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = (value_122._fields[3].get() if value_122._addressed & (1 << 3) else value_122._fields[3])
                _stmt_stack[-1].append(value_123)
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    try:
                        value_125 = local_t2p_l5016_3a297eb75b_1.get()
                        value_126 = local_t2p_l5017_923756c6e0_2.get()
                        value_127 = _storage._copy_722c8d56560652(value_126, False)
                        value_128 = local_t2p_l5019_387df45591_13
                        value_129 = Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(value_125, value_127, value_128)
                        local_t2p_l5024_fb067e6d2a_129 = _roots.bind(_Cell(value_129))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = _roots.keep(local_t2p_l5024_fb067e6d2a_129)
                    value_132 = value_131
                value_133 = value_124.capacity
                try:
                    value_124.cells.append(_Cell(value_132))
                    value_134 = len(value_124.cells)
                    value_124.capacity = value_133 if value_134 <= value_133 else max(value_134, max(1, value_133 * 2))
                    if value_124.capacity != value_133:
                        value_124.owner = object()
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
                value_135 = local_t2p_l5016_3a297eb75b_1.get()
                value_136 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_137 = value_135 == value_136
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l5022_4a32c243d8_62
                    if value_139 is None:
                        raise PortableFault(1, None)
                    value_140 = value_139.get()
                    _stmt_stack[-1].append(value_140)
                    value_141 = (value_140._fields[2].get() if value_140._addressed & (1 << 2) else value_140._fields[2])
                    value_142 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                    value_143 = value_141 == value_142
                    value_144 = value_143
                    if not value_143:
                        value_145 = local_t2p_l5022_4a32c243d8_62
                        if value_145 is None:
                            raise PortableFault(1, None)
                        value_146 = value_145.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = (value_146._fields[2].get() if value_146._addressed & (1 << 2) else value_146._fields[2])
                        value_148 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        value_149 = value_147 == value_148
                        value_144 = value_149
                    value_138 = value_144
                if value_138:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l5022_4a32c243d8_62
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, value_151)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_153 = local_t2p_l5022_4a32c243d8_62
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                        value_156 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        value_157 = value_155 == value_156
                        value_158 = value_157
                        if not value_157:
                            value_159 = local_t2p_l5022_4a32c243d8_62
                            if value_159 is None:
                                raise PortableFault(1, None)
                            value_160 = value_159.get()
                            _stmt_stack[-1].append(value_160)
                            value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
                            value_162 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.get()
                            value_163 = value_161 == value_162
                            value_158 = value_163
                        if value_158:
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l5022_4a32c243d8_62
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l5016_3a297eb75b_1.get()
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = local_t2p_l5017_923756c6e0_2.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = _storage._copy_722c8d56560652(value_168, False)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, value_165, value_167, value_170)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_172 = local_t2p_l5019_387df45591_13
                if value_172 is None:
                    raise PortableFault(1, None)
                value_173 = value_172.get()
                _stmt_stack[-1].append(value_173)
                value_174 = (value_173._fields[0].get() if value_173._addressed & (1 << 0) else value_173._fields[0])
                _stmt_stack[-1].append(value_174)
                value_175 = _storage._copy_722c8d56560652(value_174, False)
                _stmt_stack[-1].append(value_175)
                raise _Return(value_175)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, local_t2p_l5025_e4bd63a22f_0, local_t2p_l5026_a2290afc54_1):
    "Generated function: fn_t2p_rt_async_generator_ts_next_8716____2190e227ee"
    global _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee = True
    with state._heap.frame(state, (local_t2p_l5025_e4bd63a22f_0, local_t2p_l5026_a2290afc54_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5025_e4bd63a22f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5026_a2290afc54_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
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

_linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = False
def fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, local_t2p_l5027_6525e61d02_0, local_t2p_l5028_5d81010ed6_1):
    "Generated function: fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a"
    global _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = True
    with state._heap.frame(state, (local_t2p_l5027_6525e61d02_0, local_t2p_l5028_5d81010ed6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5027_6525e61d02_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5028_5d81010ed6_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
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

_linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = False
def fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, local_t2p_l5029_949841633e_0, local_t2p_l5030_5ecd157035_1):
    "Generated function: fn_t2p_rt_async_generator_ts_fail_8926____85334f569e"
    global _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = True
    with state._heap.frame(state, (local_t2p_l5029_949841633e_0, local_t2p_l5030_5ecd157035_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5029_949841633e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5030_5ecd157035_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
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

def fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, local_t2p_l5031_3c8d650d3a_0, local_t2p_l5032_f0e87d3d1b_1):
    "Generated function: fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l5031_3c8d650d3a_0.get()
            value_4 = _storage._copy_722c8d56560652(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5031_3c8d650d3a_0, local_t2p_l5032_f0e87d3d1b_1, _leaf_result))

_linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = False
def fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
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
                value_6 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l5033_b3990c8571_12 = value_12
                _roots.scopes[-1].append(local_t2p_l5033_b3990c8571_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5033_b3990c8571_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("[Symbol.asyncIterator]")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_21()
                    return _Function(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_15, value_18, value_25, value_26, value_27, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l5033_b3990c8571_12
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("AsyncIterator.prototype")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_31, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l5033_b3990c8571_12
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_35)
                _stmt_stack[-1].append(value_36)
                state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value = _storage._store_722c8d56560652(state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.get()
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _roots.operands[0].append(value_38)
                return value_38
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
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.get()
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
                value_6 = fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5034_edf2a2c54a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5034_edf2a2c54a_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l5034_edf2a2c54a_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l5035_1ccbef3d73_14 = value_14
                _roots.scopes[-1].append(local_t2p_l5035_1ccbef3d73_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l5035_1ccbef3d73_14
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value = _storage._store_722c8d56560652(state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value, value_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l5036_d34e0a64ff_19 = value_19
                _roots.scopes[-1].append(local_t2p_l5036_d34e0a64ff_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l5034_edf2a2c54a_10
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("constructor")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5036_d34e0a64ff_19
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, value_23, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l5034_edf2a2c54a_10
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("next")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("next")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(1.0)
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_32, value_33, value_40, value_41, value_42, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l5034_edf2a2c54a_10
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("return")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("return")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(1.0)
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_50()
                    return _Function(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_46, value_47, value_54, value_55, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l5034_edf2a2c54a_10
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("throw")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("throw")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(1.0)
                _stmt_stack[-1].append(value_63)
                def value_64():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_64()
                    return _Function(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e), (state, ))
                value_65 = _roots.keep(value_64())
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_62, value_63, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_60, value_61, value_68, value_69, value_70, value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l5034_edf2a2c54a_10
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("AsyncGenerator.prototype")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_74, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l5036_d34e0a64ff_19
                value_78 = _storage._read_tag_722c8d56560652(value_77, _roots.operands[-1])
                value_79 = value_78 == 7
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l5036_d34e0a64ff_19
                        if value_80.tag != 7:
                            raise PortableFault(1, None)
                        value_81 = value_80._read(0)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("prototype")
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l5035_1ccbef3d73_14
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(False)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_82, value_83, value_86, value_87, value_88, value_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l5035_1ccbef3d73_14
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _roots.operands[0].append(value_92)
                return value_92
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
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474(state, local_t2p_l5037_db2f8a59b8_0, local_t2p_l5038_dccd5839aa_1, local_t2p_l5039_8c85573b85_2, local_t2p_l5040_b8807351f0_3):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474 = True
    with state._heap.frame(state, (local_t2p_l5037_db2f8a59b8_0, local_t2p_l5038_dccd5839aa_1, local_t2p_l5039_8c85573b85_2, local_t2p_l5040_b8807351f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5037_db2f8a59b8_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5038_dccd5839aa_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5039_8c85573b85_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5040_b8807351f0_3.get()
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
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l5041_c2e912a596_21 = value_21
                _roots.scopes[-1].append(local_t2p_l5041_c2e912a596_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l5041_c2e912a596_21
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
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
                    value_29 = local_t2p_l5041_c2e912a596_21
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
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_33)
                _stmt_stack[-1].append(value_34)
                if value_27 is not None:
                    raise value_27
                value_28._cell(0).value = _storage._store_722c8d56560652(value_28._cell(0).value, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_36, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l5042_c6fa46c8cc_41 = value_41
                _roots.scopes[-1].append(local_t2p_l5042_c6fa46c8cc_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l5041_c2e912a596_21
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5042_c6fa46c8cc_41
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, value_46, value_49, value_50, value_51, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l5041_c2e912a596_21
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = value_54._read(0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("AsyncGeneratorFunction.instance")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l5041_c2e912a596_21
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _roots.operands[0].append(value_60)
                return value_60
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
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06(state, local_t2p_l5043_ee0e7f8d26_0, local_t2p_l5044_bbc23d999e_1, local_t2p_l5045_074f275d3f_2, local_t2p_l5046_022bff1df2_3):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06 = True
    with state._heap.frame(state, (local_t2p_l5043_ee0e7f8d26_0, local_t2p_l5044_bbc23d999e_1, local_t2p_l5045_074f275d3f_2, local_t2p_l5046_022bff1df2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5044_bbc23d999e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5045_074f275d3f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5047_9d5dd1035d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5047_9d5dd1035d_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = None
                try:
                    value_14 = local_t2p_l5047_9d5dd1035d_10
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = local_t2p_l5046_022bff1df2_3.get()
                if value_12 is not None:
                    raise value_12
                value_13._cell(4).value = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l5047_9d5dd1035d_10
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                if value_18 is not None:
                    raise value_18
                value_19._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l5043_ee0e7f8d26_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5047_9d5dd1035d_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b(state, local_t2p_l5048_21cd978113_0, local_t2p_l5049_454e55d01d_1, local_t2p_l5050_1b1cd98dec_2):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b = True
    with state._heap.frame(state, (local_t2p_l5048_21cd978113_0, local_t2p_l5049_454e55d01d_1, local_t2p_l5050_1b1cd98dec_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l5051_f4c33507dc_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l5051_f4c33507dc_4)
                    value_7 = value_6
                local_t2p_l5052_d84e772844_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5052_d84e772844_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5049_454e55d01d_1.get()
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
                value_13 = local_t2p_l5052_d84e772844_7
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
                    value_23 = local_t2p_l5049_454e55d01d_1.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                value_26 = local_t2p_l5050_1b1cd98dec_2.get()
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
                value_27 = local_t2p_l5049_454e55d01d_1.get()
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
                value_30 = local_t2p_l5052_d84e772844_7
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
                        value_36 = local_t2p_l5052_d84e772844_7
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
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_42)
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
                value_44 = local_t2p_l5049_454e55d01d_1.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[8].get() if value_45._addressed & (1 << 8) else value_45._fields[8])
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell("t2p: async generator completed during parameter initialization")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l5049_454e55d01d_1.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[12].get() if value_50._addressed & (1 << 12) else value_50._fields[12])
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = len(value_52.cells)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = value_54 > 0
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l5049_454e55d01d_1.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[12].get() if value_57._addressed & (1 << 12) else value_57._fields[12])
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l5049_454e55d01d_1.get()
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[12].get() if value_60._addressed & (1 << 12) else value_60._fields[12])
                        _stmt_stack[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = len(value_62.cells)
                        value_64 = int(value_63) & ((1 << 64) - 1)
                        value_65 = value_64 - 1
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_67 = value_58.get()
                        _stmt_stack[-1].append(value_67)
                        if value_66 < 0 or value_66 > len(value_67.cells):
                            raise PortableFault(1, None)
                        for value_68 in value_67.cells[value_66:]:
                            value_68.clear()
                        del value_67.cells[value_66:]
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l5048_21cd978113_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._copy_722c8d56560652(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5049_454e55d01d_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                _roots.operands[0].append(value_74)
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

_linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = False
def fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, local_t2p_l5053_ea8ae35086_0, local_t2p_l5054_0f1669753c_1):
    "Generated function: fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c"
    global _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = True
    with state._heap.frame(state, (local_t2p_l5053_ea8ae35086_0, local_t2p_l5054_0f1669753c_1,)) as _roots:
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
                                local_t2p_l5055_b3e592f4ce_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l5055_b3e592f4ce_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l5054_0f1669753c_1.get()
                                value_8 = _Cell(value_7)
                                value_9 = _Vector([value_8], 1)
                                local_t2p_l5056_302f570620_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l5056_302f570620_9)
                            value_12 = value_11
                        value_13 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f.get()
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l5057_a5b6d10dc4_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l5057_a5b6d10dc4_14)
                            value_17 = value_16
                        value_18 = _roots.keep(Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_6, value_12, value_13, value_17, 0.0))
                        local_t2p_l5058_ebdb7a4bc4_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l5058_ebdb7a4bc4_18)
                    value_21 = value_20
                local_t2p_l5059_3ecfa92a99_21 = value_21
                _roots.scopes[-1].append(local_t2p_l5059_3ecfa92a99_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l5054_0f1669753c_1.get()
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
                value_27 = local_t2p_l5059_3ecfa92a99_21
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
                value_36 = local_t2p_l5054_0f1669753c_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5059_3ecfa92a99_21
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
                value_38 = local_t2p_l5053_ea8ae35086_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("prototype")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l5060_5defea8beb_42 = value_42
                _roots.scopes[-1].append(local_t2p_l5060_5defea8beb_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l5060_5defea8beb_42
                value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                value_46 = value_45 == 7
                if value_46:
                    value_48 = local_t2p_l5060_5defea8beb_42
                    value_49 = _storage._copy_722c8d56560652(value_48, False)
                    _stmt_stack[-1].append(value_49)
                    value_47 = value_49
                else:
                    value_50 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state)
                    _stmt_stack[-1].append(value_50)
                    value_47 = value_50
                local_t2p_l5061_2873bc95e7_50 = value_47
                _roots.scopes[-1].append(local_t2p_l5061_2873bc95e7_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l5061_2873bc95e7_50
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(25, ())
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_54, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l5062_4b22123e14_57 = value_57
                _roots.scopes[-1].append(local_t2p_l5062_4b22123e14_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47.get()
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5062_4b22123e14_57
                value_61 = local_t2p_l5059_3ecfa92a99_21
                if not isinstance(value_59, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_59.check(state._heap, value_60, 1, "t2p: invalid weak-table handle")
                value_59.set_entry(value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l5062_4b22123e14_57
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c(state, local_t2p_l5063_32fa383298_0, local_t2p_l5064_f760c6919f_1, local_t2p_l5065_81ea81d4a1_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c = True
    with state._heap.frame(state, (local_t2p_l5063_32fa383298_0, local_t2p_l5064_f760c6919f_1, local_t2p_l5065_81ea81d4a1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5064_f760c6919f_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5066_ff7962162c_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l5066_ff7962162c_10.get()
                value_13 = _storage._read_tag_722c8d56560652(value_12, None)
                value_14 = value_13 == 1
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l5066_ff7962162c_10.get()
                    value_17 = _storage._read_tag_722c8d56560652(value_16, None)
                    value_18 = value_17 == 0
                    value_15 = value_18
                local_t2p_l5067_35980c168a_18 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l5067_35980c168a_18
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l5064_f760c6919f_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("iterator")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l5066_ff7962162c_10.value = _storage._store_722c8d56560652(local_t2p_l5066_ff7962162c_10.value, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l5066_ff7962162c_10.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5064_f760c6919f_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l5068_2174e06686_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l5068_2174e06686_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_30, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l5069_66ef3e84cd_39 = value_39
                _roots.scopes[-1].append(local_t2p_l5069_66ef3e84cd_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l5069_66ef3e84cd_39
                value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                value_43 = value_42 != 7
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l5067_35980c168a_18
                        if value_44:
                            value_45 = "Result of the Symbol.iterator method is not an object"
                        else:
                            value_45 = "Result of the Symbol.asyncIterator method is not an object"
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_46)
                        _stmt_stack[-1].append(value_47)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l5067_35980c168a_18
                        value_49 = local_t2p_l5069_66ef3e84cd_39
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l5069_66ef3e84cd_39
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("next")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l5065_81ea81d4a1_2.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _roots.keep(Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(value_48, value_50, value_55, value_56))
                        local_t2p_l5070_ac96653b16_57 = _roots.bind(_Cell(value_57))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l5070_ac96653b16_57)
                    value_60 = value_59
                local_t2p_l5071_562c20205d_60 = value_60
                _roots.scopes[-1].append(local_t2p_l5071_562c20205d_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l5063_32fa383298_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5071_562c20205d_60
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_68)
                state._heap.poll()
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_63, value_65, value_67, value_69)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, local_t2p_l5072_ed0e9de60e_0, local_t2p_l5073_f8ae1e9f05_1, local_t2p_l5074_145c2843e1_2, local_t2p_l5075_8b65c283a6_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56"
    global _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56 = True
    with state._heap.frame(state, (local_t2p_l5072_ed0e9de60e_0, local_t2p_l5073_f8ae1e9f05_1, local_t2p_l5074_145c2843e1_2, local_t2p_l5075_8b65c283a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                local_t2p_l5076_7568308974_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l5073_f8ae1e9f05_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5074_145c2843e1_2.get()
                        value_11 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                        value_12 = value_10 == value_11
                        if value_12:
                            value_13 = "next"
                        else:
                            value_14 = local_t2p_l5074_145c2843e1_2.get()
                            value_15 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                            value_16 = value_14 == value_15
                            if value_16:
                                value_17 = "throw"
                            else:
                                value_17 = "return"
                            value_13 = value_17
                        local_t2p_l5077_d01226cfad_17 = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5073_f8ae1e9f05_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5073_f8ae1e9f05_1.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5077_d01226cfad_17
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = local_t2p_l5075_8b65c283a6_3.get()
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                value_33 = _Cell(value_32)
                                value_34 = _Vector([value_33], 1)
                                local_t2p_l5078_a00e8119a8_34 = _roots.bind(_Cell(value_34))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l5078_a00e8119a8_34)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_23, value_28, value_30, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l5076_7568308974_5.value = _storage._store_722c8d56560652(local_t2p_l5076_7568308974_5.value, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_40 = local_t2p_l5073_f8ae1e9f05_1.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                            value_43 = _storage._copy_722c8d56560652(value_42, False)
                            local_t2p_l5079_3402b8aa70_43 = _roots.bind(_Cell(value_43))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l5074_145c2843e1_2.get()
                            value_46 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                            value_47 = value_45 != value_46
                            if value_47:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l5073_f8ae1e9f05_1.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l5074_145c2843e1_2.get()
                                    value_54 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                                    value_55 = value_53 == value_54
                                    if value_55:
                                        value_56 = "throw"
                                    else:
                                        value_56 = "return"
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l5079_3402b8aa70_43.value = _storage._store_722c8d56560652(local_t2p_l5079_3402b8aa70_43.value, value_58)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_59 = local_t2p_l5079_3402b8aa70_43.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _storage._read_tag_722c8d56560652(value_59, _roots.operands[-1])
                                    value_61 = value_60 == 0
                                    value_62 = value_61
                                    if not value_61:
                                        value_63 = local_t2p_l5079_3402b8aa70_43.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _storage._read_tag_722c8d56560652(value_63, _roots.operands[-1])
                                        value_65 = value_64 == 1
                                        value_62 = value_65
                                    if value_62:
                                        def value_66():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_67 = local_t2p_l5074_145c2843e1_2.get()
                                                    value_68 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                                                    value_69 = value_67 == value_68
                                                    if value_69:
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l5072_ed0e9de60e_0.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = local_t2p_l5075_8b65c283a6_3.get()
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = _storage._copy_722c8d56560652(value_72, False)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_71, value_74)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_76 = local_t2p_l5073_f8ae1e9f05_1.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    if value_76 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_76.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell("return")
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l5080_8fa58fe093_82 = value_82
                                                    _roots.scopes[-1].append(local_t2p_l5080_8fa58fe093_82)
                                                try:
                                                    local_t2p_l5081_d95fe30301_83 = "The iterator does not provide a 'throw' method."
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_85 = local_t2p_l5080_8fa58fe093_82
                                                    value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                                                    value_87 = value_86 == 1
                                                    value_88 = value_87
                                                    if not value_87:
                                                        value_89 = local_t2p_l5080_8fa58fe093_82
                                                        value_90 = _storage._read_tag_722c8d56560652(value_89, _roots.operands[-1])
                                                        value_91 = value_90 == 0
                                                        value_88 = value_91
                                                    if value_88:
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l5081_d95fe30301_83
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_95 = local_t2p_l5080_8fa58fe093_82
                                                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = local_t2p_l5073_f8ae1e9f05_1.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    if value_98 is None:
                                                        raise PortableFault(1, None)
                                                    value_99 = value_98.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _storage._copy_722c8d56560652(value_100, False)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_103 = _Vector([], 0)
                                                            local_t2p_l5082_5ab31e2fb6_103 = _roots.bind(_Cell(value_103))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_105 = _roots.keep(local_t2p_l5082_5ab31e2fb6_103)
                                                        value_106 = value_105
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_97, value_102, value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    local_t2p_l5083_30853bd967_108 = value_108
                                                    _roots.scopes[-1].append(local_t2p_l5083_30853bd967_108)
                                                with _roots.heap.statement_context:
                                                    value_110 = local_t2p_l5072_ed0e9de60e_0.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l5083_30853bd967_108
                                                    value_113 = _storage._copy_722c8d56560652(value_112, False)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = local_t2p_l5081_d95fe30301_83
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    def value_117(capture0):
                                                        def invoke(argument1):
                                                            return fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, capture0, _Cell(argument1))
                                                        def clone():
                                                            value_118 = capture0.get()
                                                            value_119 = _Cell(value_118)
                                                            return value_117(value_119)
                                                        return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c), (state, capture0,))
                                                    value_120 = _roots.keep(value_117(value_116))
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_111, value_114, value_121)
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
                                        value_66()
                                    else:
                                        pass
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_123 = local_t2p_l5079_3402b8aa70_43.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = _storage._copy_722c8d56560652(value_123, False)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5073_f8ae1e9f05_1.get()
                            _stmt_stack[-1].append(value_126)
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = (value_127._fields[1].get() if value_127._addressed & (1 << 1) else value_127._fields[1])
                            _stmt_stack[-1].append(value_128)
                            value_129 = _storage._copy_722c8d56560652(value_128, False)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            with _roots.heap.scope_context:
                                try:
                                    value_131 = local_t2p_l5075_8b65c283a6_3.get()
                                    value_132 = _storage._copy_722c8d56560652(value_131, False)
                                    value_133 = _Cell(value_132)
                                    value_134 = _Vector([value_133], 1)
                                    local_t2p_l5084_03a290f606_134 = _roots.bind(_Cell(value_134))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_136 = _roots.keep(local_t2p_l5084_03a290f606_134)
                                value_137 = value_136
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_125, value_130, value_138)
                            _stmt_stack[-1].append(value_139)
                            local_t2p_l5076_7568308974_5.value = _storage._store_722c8d56560652(local_t2p_l5076_7568308974_5.value, value_139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l5072_ed0e9de60e_0.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l5076_7568308974_5.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _storage._copy_722c8d56560652(value_142, False)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l5073_f8ae1e9f05_1.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l5074_145c2843e1_2.get()
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                def value_149(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_150 = capture0.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture1.get()
                        value_153 = _Cell(value_152)
                        return value_149(value_151, value_153)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c), (state, capture0, capture1,))
                value_154 = _roots.keep(value_149(value_146, value_148))
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_141, value_144, value_155)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, local_t2p_l5085_b35b114388_0, local_t2p_l5086_94a7490b89_1, local_t2p_l5087_f02fa06080_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e = True
    with state._heap.frame(state, (local_t2p_l5085_b35b114388_0, local_t2p_l5086_94a7490b89_1, local_t2p_l5087_f02fa06080_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5085_b35b114388_0.get()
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
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8)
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
                value_11 = local_t2p_l5085_b35b114388_0.get()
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
                local_t2p_l5088_652994e2e3_15 = value_15
                _roots.scopes[-1].append(local_t2p_l5088_652994e2e3_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l5088_652994e2e3_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5086_94a7490b89_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_18, value_20, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = None
                try:
                    value_28 = local_t2p_l5085_b35b114388_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l5087_f02fa06080_2.get()
                if value_26 is not None:
                    raise value_26
                value_27._cell(4).value = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l5088_652994e2e3_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_33)
                value_35 = value_34 > 0.0
                if value_35:
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l5088_652994e2e3_15
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = local_t2p_l5088_652994e2e3_15
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = (value_41._fields[4].get() if value_41._addressed & (1 << 4) else value_41._fields[4])
                            value_43 = value_42
                            if math.isnan(value_43):
                                value_43 = 0
                            elif math.isinf(value_43):
                                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                            else:
                                value_43 = int(value_43)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            if value_44 < 0 or value_44 >= len(value_39.cells):
                                raise PortableFault(1, None)
                            value_45 = value_39.cells[value_44].get()
                            local_t2p_l5089_e805c2227d_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l5089_e805c2227d_45)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l5088_652994e2e3_15
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l5089_e805c2227d_45
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l5089_e805c2227d_45
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                            _stmt_stack[-1].append(value_55)
                            value_56 = _storage._copy_722c8d56560652(value_55, False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_48, value_52, value_57)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_59 = None
                try:
                    value_61 = local_t2p_l5085_b35b114388_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = local_t2p_l5086_94a7490b89_1.get()
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                if value_59 is not None:
                    raise value_59
                value_60._cell(5).value = _storage._store_722c8d56560652(value_60._cell(5).value, value_65)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_66 = None
                try:
                    value_68 = local_t2p_l5085_b35b114388_0.get()
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                if value_66 is not None:
                    raise value_66
                value_67._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_71 = None
                try:
                    value_73 = local_t2p_l5088_652994e2e3_15
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73.get()
                    value_72 = value_74
                except PortableFault as value_75:
                    value_71 = value_75
                    value_72 = None
                value_76 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3.get()
                if value_71 is not None:
                    raise value_71
                value_72._cell(2).value = value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8(state, local_t2p_l5090_4b9058437e_0, local_t2p_l5091_0baa3d47ab_1, local_t2p_l5092_2f067398e0_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = True
    with state._heap.frame(state, (local_t2p_l5090_4b9058437e_0, local_t2p_l5091_0baa3d47ab_1, local_t2p_l5092_2f067398e0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l5090_4b9058437e_0.get()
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
                value_10 = local_t2p_l5090_4b9058437e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5092_2f067398e0_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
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
                value_21 = local_t2p_l5090_4b9058437e_0.get()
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
def fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10(state, local_t2p_l5093_99d1ecb983_0, local_t2p_l5094_bfed0206d6_1, local_t2p_l5095_9a905ebc83_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10 = True
    with state._heap.frame(state, (local_t2p_l5093_99d1ecb983_0, local_t2p_l5094_bfed0206d6_1, local_t2p_l5095_9a905ebc83_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l5093_99d1ecb983_0.get()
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
                value_10 = local_t2p_l5093_99d1ecb983_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5095_9a905ebc83_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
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
                value_21 = local_t2p_l5093_99d1ecb983_0.get()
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, local_t2p_l5096_dcb36aefd5_0, local_t2p_l5097_1c3b9fc206_1, local_t2p_l5098_0bf17748fd_2, local_t2p_l5099_e5e79b65eb_3) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa"
    with state._heap.frame(state, (local_t2p_l5096_dcb36aefd5_0, local_t2p_l5097_1c3b9fc206_1, local_t2p_l5098_0bf17748fd_2, local_t2p_l5099_e5e79b65eb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5099_e5e79b65eb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5098_0bf17748fd_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5096_dcb36aefd5_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5097_1c3b9fc206_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_6, value_8, value_10, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, local_t2p_l5100_e87849f283_0, local_t2p_l5101_605a439bf7_1, local_t2p_l5102_9cdc7caa64_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070 = True
    with state._heap.frame(state, (local_t2p_l5100_e87849f283_0, local_t2p_l5101_605a439bf7_1, local_t2p_l5102_9cdc7caa64_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5100_e87849f283_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5101_605a439bf7_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5102_9cdc7caa64_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, value_5, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4(state, local_t2p_l5103_e7d95fd790_0, local_t2p_l5104_7ab4c773ea_1, local_t2p_l5105_12cbc62b74_2, local_t2p_l5106_3121d7484e_3):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4"
    with state._heap.frame(state, (local_t2p_l5103_e7d95fd790_0, local_t2p_l5104_7ab4c773ea_1, local_t2p_l5105_12cbc62b74_2, local_t2p_l5106_3121d7484e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5104_7ab4c773ea_1.get()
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
                value_10 = local_t2p_l5103_e7d95fd790_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5105_12cbc62b74_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5106_3121d7484e_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, capture0, capture1, capture2)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _storage._copy_722c8d56560652(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_17(value_19, value_21, value_24)
                    return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070), (state, capture0, capture1, capture2,))
                value_25 = _roots.keep(value_17(value_11, value_13, value_16))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_26 = value_9.invoke(value_25)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, local_t2p_l5107_9899a2a582_0, local_t2p_l5108_c86d92b8e9_1, local_t2p_l5109_18e1990d97_2):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = True
    with state._heap.frame(state, (local_t2p_l5107_9899a2a582_0, local_t2p_l5108_c86d92b8e9_1, local_t2p_l5109_18e1990d97_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5107_9899a2a582_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                value_6 = local_t2p_l5109_18e1990d97_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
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
def fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, local_t2p_l5110_1825155b5e_0, local_t2p_l5111_ff43bcb939_1, local_t2p_l5112_716a788377_2, local_t2p_l5113_53ddac1dc7_3):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935 = True
    with state._heap.frame(state, (local_t2p_l5110_1825155b5e_0, local_t2p_l5111_ff43bcb939_1, local_t2p_l5112_716a788377_2, local_t2p_l5113_53ddac1dc7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5111_ff43bcb939_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5110_1825155b5e_0.get()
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
                value_17 = local_t2p_l5113_53ddac1dc7_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c(state, local_t2p_l5114_ab114b2219_0, local_t2p_l5115_5a6b861f4d_1, local_t2p_l5116_5f7f03c124_2, local_t2p_l5117_2a07da5e21_3, local_t2p_l5118_dd1d7919ea_4):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c"
    with state._heap.frame(state, (local_t2p_l5114_ab114b2219_0, local_t2p_l5115_5a6b861f4d_1, local_t2p_l5116_5f7f03c124_2, local_t2p_l5117_2a07da5e21_3, local_t2p_l5118_dd1d7919ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5114_ab114b2219_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5115_5a6b861f4d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5117_2a07da5e21_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5118_dd1d7919ea_4.get()
                _stmt_stack[-1].append(value_11)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_12 = value_6.invoke(value_8, value_10, value_11)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638(state, local_t2p_l5119_2489c7a614_0, local_t2p_l5120_13718f2fa0_1, local_t2p_l5121_b1fec94539_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638"
    with state._heap.frame(state, (local_t2p_l5119_2489c7a614_0, local_t2p_l5120_13718f2fa0_1, local_t2p_l5121_b1fec94539_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5120_13718f2fa0_1.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l5119_2489c7a614_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l5121_b1fec94539_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = value_6.capacity
                        try:
                            value_6.cells.append(_Cell(value_8))
                            value_10 = len(value_6.cells)
                            value_6.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                            if value_6.capacity != value_9:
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

def fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340(state, local_t2p_l5122_a4baffda4e_0, local_t2p_l5123_15171601e6_1, local_t2p_l5124_177bda7da7_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340"
    with state._heap.frame(state, (local_t2p_l5122_a4baffda4e_0, local_t2p_l5123_15171601e6_1, local_t2p_l5124_177bda7da7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l5122_a4baffda4e_0.get()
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
                value_10 = local_t2p_l5122_a4baffda4e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5123_15171601e6_1.get()
                if value_12:
                    value_14 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068.get()
                    value_13 = value_14
                else:
                    value_15 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040.get()
                    value_13 = value_15
                value_16 = _Cell(value_13)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5124_177bda7da7_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_11, value_16, value_19, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5122_a4baffda4e_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, local_t2p_l5125_dd178df534_0, local_t2p_l5126_347077fd7e_1) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c = True
    with state._heap.frame(state, (local_t2p_l5125_dd178df534_0, local_t2p_l5126_347077fd7e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5126_347077fd7e_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l5126_347077fd7e_1.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_12)
                        value_14 = "Iterator result " + value_13
                        value_15 = value_14 + " is not an object"
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5125_dd178df534_0.get()
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, local_t2p_l5127_2a060867ab_0, local_t2p_l5128_701481e2a3_1, local_t2p_l5129_cfd9917c6d_2) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c = True
    with state._heap.frame(state, (local_t2p_l5127_2a060867ab_0, local_t2p_l5128_701481e2a3_1, local_t2p_l5129_cfd9917c6d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l5129_cfd9917c6d_2.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                local_t2p_l5130_5ee4417f09_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5130_5ee4417f09_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5130_5ee4417f09_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 7
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l5130_5ee4417f09_7
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_14)
                        value_16 = "Iterator result " + value_15
                        value_17 = value_16 + " is not an object"
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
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
                value_20 = local_t2p_l5130_5ee4417f09_7
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("done")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25)
                local_t2p_l5131_07cf8b373b_26 = value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l5130_5ee4417f09_7
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("value")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l5132_c82286ea7c_32 = value_32
                _roots.scopes[-1].append(local_t2p_l5132_c82286ea7c_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l5131_07cf8b373b_26
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l5128_701481e2a3_1.get()
                        value_36 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16.get()
                        value_37 = value_35 == value_36
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l5129_cfd9917c6d_2.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l5132_c82286ea7c_32
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_39, value_42)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_44 = None
                                try:
                                    value_46 = local_t2p_l5129_cfd9917c6d_2.get()
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_45 = value_47
                                except PortableFault as value_48:
                                    value_44 = value_48
                                    value_45 = None
                                value_49 = local_t2p_l5132_c82286ea7c_32
                                value_50 = _storage._copy_722c8d56560652(value_49, False)
                                if value_44 is not None:
                                    raise value_44
                                value_45._cell(5).value = _storage._store_722c8d56560652(value_45._cell(5).value, value_50)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_51 = None
                                try:
                                    value_53 = local_t2p_l5129_cfd9917c6d_2.get()
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_52 = value_54
                                except PortableFault as value_55:
                                    value_51 = value_55
                                    value_52 = None
                                value_56 = local_t2p_l5127_2a060867ab_0.get()
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                if value_51 is not None:
                                    raise value_51
                                value_52._cell(4).value = value_58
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
                value_59 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463.get()
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5129_cfd9917c6d_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2.get()
                _stmt_stack[-1].append(value_61)
                if not isinstance(value_59, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_59.check(state._heap, value_60, 1, "t2p: invalid weak-table handle")
                value_62 = _roots.keep(value_59.entries.get(id(value_60)))
                if value_62 is None:
                    value_63 = value_61
                else:
                    value_63 = value_62[1]
                value_64 = _roots.keep(value_63)
                local_t2p_l5133_d4927b6047_64 = value_64
                _roots.scopes[-1].append(local_t2p_l5133_d4927b6047_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l5133_d4927b6047_64
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 == 0.0
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("t2p: async yield* lost its generator")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_74)
                        _stmt_stack[-1].append(value_75)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l5133_d4927b6047_64
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l5127_2a060867ab_0.get()
                _stmt_stack[-1].append(value_80)
                value_81 = value_79.capacity
                try:
                    value_79.cells.append(_Cell(value_80))
                    value_82 = len(value_79.cells)
                    value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                    if value_79.capacity != value_81:
                        value_79.owner = object()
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
                value_83 = local_t2p_l5129_cfd9917c6d_2.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l5132_c82286ea7c_32
                value_86 = _storage._copy_722c8d56560652(value_85, False)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l5127_2a060867ab_0.get()
                _stmt_stack[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, value_84, value_87, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l71381_3e429d1bd4_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l71381_3e429d1bd4_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l71382_0c12557240_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l71382_0c12557240_5)
                            value_8 = value_7
                        value_9 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e.get()
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l71383_62e51e8413_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l71383_62e51e8413_10)
                            value_13 = value_12
                        value_14 = _roots.keep(Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_4, value_8, value_9, value_13, 0.0))
                        local_t2p_l71384_f7163b6bf2_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l71384_f7163b6bf2_14)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_d1fba5dbda(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_d1fba5dbda"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_9ac499a1eb(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_9ac499a1eb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_884c1fdf1a(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_884c1fdf1a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_108ac24561(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_108ac24561"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c88fd8ba00(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c88fd8ba00"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a14d0c359c(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a14d0c359c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_b40244de8d(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_b40244de8d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_8e12901058(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_8e12901058"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_ecb5af74be(state):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_ecb5af74be"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_97b16aecc7(state):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_97b16aecc7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039(state)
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

def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_61834a39d8(state):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_61834a39d8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18(state)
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

_linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312 = False
def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312(state):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_c859795312 = True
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

_linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58 = False
def fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58(state):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58"
    global _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_u7432705f7_a17289ff58 = True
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
