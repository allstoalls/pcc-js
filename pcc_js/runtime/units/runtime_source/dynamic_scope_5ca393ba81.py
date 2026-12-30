# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636343739366536313664363936333566373336333666373036353566373437335f733433373537323733366637323566333733383338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

class Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636343739366536313664363936333566373336333666373036353566373437335f7334313633373436393736363137343639366636653566333833333335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

    @property
    def _slot_scope_5f161c9149(self):
        return self._cell(2)

    @property
    def _slot_self_06c604b332(self):
        return self._cell(3)

    @property
    def _slot_readGlobal_6aa469c9fe(self):
        return self._cell(4)

class Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636343739366536313664363936333566373336333666373036353566373437335f733532363536363635373236353665363336353566333933353331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(1)

def fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef(state, local_t2p_l11929_d5b84faf25_0) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l11929_d5b84faf25_0.get()
            value_3 = value_2 >= 9.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l11929_d5b84faf25_0.get()
                value_6 = value_5 <= 13.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l11929_d5b84faf25_0.get()
                value_9 = value_8 == 32.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l11929_d5b84faf25_0.get()
                value_12 = value_11 == 160.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l11929_d5b84faf25_0.get()
                value_15 = value_14 == 65279.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l11929_d5b84faf25_0.get()
                value_18 = value_17 == 5760.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l11929_d5b84faf25_0.get()
                value_21 = value_20 >= 8192.0
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l11929_d5b84faf25_0.get()
                    value_24 = value_23 <= 8202.0
                    value_22 = value_24
                value_19 = value_22
            value_25 = value_19
            if not value_19:
                value_26 = local_t2p_l11929_d5b84faf25_0.get()
                value_27 = value_26 == 8232.0
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l11929_d5b84faf25_0.get()
                value_30 = value_29 == 8233.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l11929_d5b84faf25_0.get()
                value_33 = value_32 == 8239.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l11929_d5b84faf25_0.get()
                value_36 = value_35 == 8287.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l11929_d5b84faf25_0.get()
                value_39 = value_38 == 12288.0
                value_37 = value_39
            _leaf_result = value_37
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11929_d5b84faf25_0, _leaf_result))

def fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, local_t2p_l11930_1c2b9a4969_0) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773"
    with state._heap.frame(state, (local_t2p_l11930_1c2b9a4969_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l11931_a1a0b0769e_1 = False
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
                        value_3 = local_t2p_l11930_1c2b9a4969_0.get()
                        _stmt_stack[-1].append(value_3)
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                        value_6 = local_t2p_l11930_1c2b9a4969_0.get()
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
                        value_13 = value_5 < value_12
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l11930_1c2b9a4969_0.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l11930_1c2b9a4969_0.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                            value_22 = value_21
                            if math.isnan(value_22):
                                value_22 = 0
                            elif math.isinf(value_22):
                                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                            else:
                                value_22 = int(value_22)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            if value_23 < 0 or value_23 >= len(value_18.cells):
                                raise PortableFault(1, None)
                            value_24 = value_18.cells[value_23].get()
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef(state, value_25)
                            value_14 = value_26
                        value_27 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l11930_1c2b9a4969_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = local_t2p_l11930_1c2b9a4969_0.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            value_35 = value_34
                            if math.isnan(value_35):
                                value_35 = 0
                            elif math.isinf(value_35):
                                value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                            else:
                                value_35 = int(value_35)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            if value_36 < 0 or value_36 >= len(value_31.cells):
                                raise PortableFault(1, None)
                            value_37 = value_31.cells[value_36].get()
                            local_t2p_l11932_bfb89b91fe_37 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l11932_bfb89b91fe_37
                            value_40 = value_39 == 10.0
                            value_41 = value_40
                            if not value_40:
                                value_42 = local_t2p_l11932_bfb89b91fe_37
                                value_43 = value_42 == 13.0
                                value_41 = value_43
                            value_44 = value_41
                            if not value_41:
                                value_45 = local_t2p_l11932_bfb89b91fe_37
                                value_46 = value_45 == 8232.0
                                value_44 = value_46
                            value_47 = value_44
                            if not value_44:
                                value_48 = local_t2p_l11932_bfb89b91fe_37
                                value_49 = value_48 == 8233.0
                                value_47 = value_49
                            if value_47:
                                try:
                                    local_t2p_l11931_a1a0b0769e_1 = True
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
                            value_50 = None
                            try:
                                value_52 = local_t2p_l11930_1c2b9a4969_0.get()
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                value_51 = value_53
                            except PortableFault as value_54:
                                value_50 = value_54
                                value_51 = None
                            value_55 = local_t2p_l11930_1c2b9a4969_0.get()
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                            value_58 = value_57 + 1.0
                            if value_50 is not None:
                                raise value_50
                            value_51._cell(1).value = value_58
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
                value_59 = local_t2p_l11931_a1a0b0769e_1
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

def fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, local_t2p_l11933_54ee6f5453_0, local_t2p_l11934_9c529769cd_1) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf"
    with state._heap.frame(state, (local_t2p_l11933_54ee6f5453_0, local_t2p_l11934_9c529769cd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11933_54ee6f5453_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11933_54ee6f5453_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                value_9 = local_t2p_l11933_54ee6f5453_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_8 >= value_15
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l11933_54ee6f5453_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l11933_54ee6f5453_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_21.cells):
                        raise PortableFault(1, None)
                    value_27 = value_21.cells[value_26].get()
                    value_28 = local_t2p_l11934_9c529769cd_1.get()
                    value_29 = value_27 != value_28
                    value_17 = value_29
                if value_17:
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
                value_30 = None
                try:
                    value_32 = local_t2p_l11933_54ee6f5453_0.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                value_35 = local_t2p_l11933_54ee6f5453_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = value_37 + 1.0
                if value_30 is not None:
                    raise value_30
                value_31._cell(1).value = value_38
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

def fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, local_t2p_l11935_2123656f5a_0) -> str:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563"
    with state._heap.frame(state, (local_t2p_l11935_2123656f5a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11935_2123656f5a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l11935_2123656f5a_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                local_t2p_l11936_619c072357_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_9 = local_t2p_l11935_2123656f5a_0.get()
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                        value_12 = local_t2p_l11935_2123656f5a_0.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = value_11 < value_18
                        value_20 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_20:
                        break
                    try:
                        try:
                            value_21 = local_t2p_l11935_2123656f5a_0.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = local_t2p_l11935_2123656f5a_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                            value_28 = value_27
                            if math.isnan(value_28):
                                value_28 = 0
                            elif math.isinf(value_28):
                                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                            else:
                                value_28 = int(value_28)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            if value_29 < 0 or value_29 >= len(value_24.cells):
                                raise PortableFault(1, None)
                            value_30 = value_24.cells[value_29].get()
                            local_t2p_l11937_afa84865d3_30 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l11937_afa84865d3_30
                            value_33 = value_32 != 36.0
                            value_34 = value_33
                            if value_33:
                                value_35 = local_t2p_l11937_afa84865d3_30
                                value_36 = value_35 != 95.0
                                value_34 = value_36
                            value_37 = value_34
                            if value_34:
                                value_38 = local_t2p_l11937_afa84865d3_30
                                value_39 = value_38 >= 65.0
                                value_40 = value_39
                                if value_39:
                                    value_41 = local_t2p_l11937_afa84865d3_30
                                    value_42 = value_41 <= 90.0
                                    value_40 = value_42
                                value_43 = not (value_40)
                                value_37 = value_43
                            value_44 = value_37
                            if value_37:
                                value_45 = local_t2p_l11937_afa84865d3_30
                                value_46 = value_45 >= 97.0
                                value_47 = value_46
                                if value_46:
                                    value_48 = local_t2p_l11937_afa84865d3_30
                                    value_49 = value_48 <= 122.0
                                    value_47 = value_49
                                value_50 = not (value_47)
                                value_44 = value_50
                            value_51 = value_44
                            if value_44:
                                value_52 = local_t2p_l11935_2123656f5a_0.get()
                                _stmt_stack[-1].append(value_52)
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                value_55 = local_t2p_l11936_619c072357_7
                                value_56 = value_54 > value_55
                                value_57 = value_56
                                if value_56:
                                    value_58 = local_t2p_l11937_afa84865d3_30
                                    value_59 = value_58 >= 48.0
                                    value_57 = value_59
                                value_60 = value_57
                                if value_57:
                                    value_61 = local_t2p_l11937_afa84865d3_30
                                    value_62 = value_61 <= 57.0
                                    value_60 = value_62
                                value_63 = not (value_60)
                                value_51 = value_63
                            if value_51:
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
                            value_64 = None
                            try:
                                value_66 = local_t2p_l11935_2123656f5a_0.get()
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                value_65 = value_67
                            except PortableFault as value_68:
                                value_64 = value_68
                                value_65 = None
                            value_69 = local_t2p_l11935_2123656f5a_0.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                            value_72 = value_71 + 1.0
                            if value_64 is not None:
                                raise value_64
                            value_65._cell(1).value = value_72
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
                value_73 = local_t2p_l11935_2123656f5a_0.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l11936_619c072357_7
                value_78 = value_77
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                value_80 = local_t2p_l11935_2123656f5a_0.get()
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                value_83 = value_82
                if math.isnan(value_83):
                    value_83 = 0
                elif math.isinf(value_83):
                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                else:
                    value_83 = int(value_83)
                value_84 = int(value_83) & ((1 << 64) - 1)
                if value_79 < 0 or value_84 < value_79 or value_84 > len(value_76.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_85 = _roots.keep(bytearray())
                for value_86 in range(value_79, value_84):
                    value_87 = _roots.keep(value_76.cells[value_86].get())
                    if not (0 <= value_87 <= 65535) or int(value_87) != value_87:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_88 = int(value_87)
                    value_85.append(value_88 & 255)
                    value_85.append(value_88 >> 8)
                try:
                    value_89 = value_85.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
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

def fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, local_t2p_l11938_558ca85d00_0, local_t2p_l11939_bd085f23ba_1) -> float:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d"
    with state._heap.frame(state, (local_t2p_l11938_558ca85d00_0, local_t2p_l11939_bd085f23ba_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_3 = local_t2p_l11938_558ca85d00_0.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_5 = len(value_4.cells)
                    value_6 = int(value_5) & ((1 << 64) - 1)
                    value_7 = float(value_6)
                    value_8 = value_7 - 1.0
                    local_t2p_l11940_52dcc61a8e_8 = value_8
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l11940_52dcc61a8e_8
                            value_11 = value_10 >= 0.0
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l11938_558ca85d00_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = local_t2p_l11940_52dcc61a8e_8
                                value_16 = value_15
                                if math.isnan(value_16):
                                    value_16 = 0
                                elif math.isinf(value_16):
                                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                else:
                                    value_16 = int(value_16)
                                value_17 = int(value_16) & ((1 << 64) - 1)
                                if value_17 < 0 or value_17 >= len(value_14.cells):
                                    raise PortableFault(1, None)
                                value_18 = value_14.cells[value_17].get()
                                value_19 = local_t2p_l11939_bd085f23ba_1.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = local_t2p_l11940_52dcc61a8e_8
                                        return value_21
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
                                value_22 = local_t2p_l11940_52dcc61a8e_8
                                value_23 = value_22 - 1.0
                                local_t2p_l11940_52dcc61a8e_8 = value_23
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
                value_24 = -(1.0)
                return value_24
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

_linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d = False
def fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d(state, local_t2p_l11941_6c10e8cf8e_0, local_t2p_l11942_dd74b279a7_1) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d"
    global _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d = True
    with state._heap.frame(state, (local_t2p_l11941_6c10e8cf8e_0, local_t2p_l11942_dd74b279a7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11941_6c10e8cf8e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l11941_6c10e8cf8e_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_722c8d56560652(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l11942_dd74b279a7_1.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_9, value_11)
                    value_13 = not (value_12)
                    value_6 = value_13
                if value_6:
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
                value_14 = local_t2p_l11941_6c10e8cf8e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("unscopables")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l11943_38a44db718_20 = value_20
                _roots.scopes[-1].append(local_t2p_l11943_38a44db718_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l11943_38a44db718_20
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 != 7
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l11943_38a44db718_20
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l11942_dd74b279a7_1.get()
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32)
                    value_34 = not (value_33)
                    value_25 = value_34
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

_linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669 = False
def fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, local_t2p_l11944_6de203a1eb_0, local_t2p_l11945_c17d9dff80_1):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669"
    global _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669 = True
    with state._heap.frame(state, (local_t2p_l11944_6de203a1eb_0, local_t2p_l11945_c17d9dff80_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l11944_6de203a1eb_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                local_t2p_l11946_74989e31a2_6 = value_6
                _roots.scopes[-1].append(local_t2p_l11946_74989e31a2_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11946_74989e31a2_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11945_c17d9dff80_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d(state, value_10, value_12)
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l11946_74989e31a2_6
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l11945_c17d9dff80_1.get()
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_16, value_18)
                            if value_19:
                                value_21 = local_t2p_l11946_74989e31a2_6
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l11945_c17d9dff80_1.get()
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_20 = value_26
                            else:
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_27)
                                state._heap.poll()
                                value_20 = value_27
                            local_t2p_l11947_dd18233a6a_27 = value_20
                            _roots.scopes[-1].append(local_t2p_l11947_dd18233a6a_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_29 = local_t2p_l11947_dd18233a6a_27
                                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                                    value_31 = local_t2p_l11946_74989e31a2_6
                                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                                    value_33 = Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_30, value_32)
                                    local_t2p_l11948_4ee867f7c3_33 = _roots.bind(_Cell(value_33))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = _roots.keep(local_t2p_l11948_4ee867f7c3_33)
                                value_36 = value_35
                            _roots.operands[0].append(value_36)
                            return value_36
                        except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l11944_6de203a1eb_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11945_c17d9dff80_1.get()
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_40, value_42)
                local_t2p_l11949_0cd269c78a_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l11949_0cd269c78a_43
                value_46 = value_45 >= 0.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l11944_6de203a1eb_0.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l11949_0cd269c78a_43
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_50, value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_54)
                                state._heap.poll()
                                value_55 = _roots.keep(Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_53, value_54))
                                local_t2p_l11950_01078d5a9d_55 = _roots.bind(_Cell(value_55))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l11950_01078d5a9d_55)
                            value_58 = value_57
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
                        value_59 = local_t2p_l11944_6de203a1eb_0.get()
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l11945_c17d9dff80_1.get()
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_63 = value_61.invoke(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_64)
                        state._heap.poll()
                        value_65 = _roots.keep(Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_63, value_64))
                        local_t2p_l11951_8849fbbbe9_65 = _roots.bind(_Cell(value_65))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l11951_8849fbbbe9_65)
                    value_68 = value_67
                _roots.operands[0].append(value_68)
                return value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, local_t2p_l11952_5b78302819_0) -> float:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c"
    with state._heap.frame(state, (local_t2p_l11952_5b78302819_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11952_5b78302819_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11952_5b78302819_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = local_t2p_l11952_5b78302819_0.get()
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
                    value_17 = local_t2p_l11952_5b78302819_0.get()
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
                    value_21 = local_t2p_l11952_5b78302819_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = value_23
                    if math.isnan(value_24):
                        value_24 = 0
                    elif math.isinf(value_24):
                        value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                    else:
                        value_24 = int(value_24)
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    if value_25 < 0 or value_25 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_26 = value_20.cells[value_25].get()
                    value_16 = value_26
                else:
                    value_27 = -(1.0)
                    value_16 = value_27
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

def fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, local_t2p_l11953_f4350f8094_0, local_t2p_l11954_4e5e8f0d5c_1) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006"
    with state._heap.frame(state, (local_t2p_l11953_f4350f8094_0, local_t2p_l11954_4e5e8f0d5c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11953_f4350f8094_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = local_t2p_l11954_4e5e8f0d5c_1.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l11955_fcda6f158e_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l11955_fcda6f158e_9)
                    value_12 = value_11
                local_t2p_l11956_81de7b7498_12 = value_12
                _roots.scopes[-1].append(local_t2p_l11956_81de7b7498_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l11953_f4350f8094_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = local_t2p_l11956_81de7b7498_12
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_16 + value_21
                value_23 = local_t2p_l11953_f4350f8094_0.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_22 > value_29
                if value_30:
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
                try:
                    local_t2p_l11957_d87472e3bb_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_32 = local_t2p_l11957_d87472e3bb_30
                            value_33 = local_t2p_l11956_81de7b7498_12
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
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l11953_f4350f8094_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l11953_f4350f8094_0.get()
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                value_47 = local_t2p_l11957_d87472e3bb_30
                                value_48 = value_46 + value_47
                                value_49 = value_48
                                if math.isnan(value_49):
                                    value_49 = 0
                                elif math.isinf(value_49):
                                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                else:
                                    value_49 = int(value_49)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                if value_50 < 0 or value_50 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_51 = value_43.cells[value_50].get()
                                value_52 = local_t2p_l11956_81de7b7498_12
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l11957_d87472e3bb_30
                                value_55 = value_54
                                if math.isnan(value_55):
                                    value_55 = 0
                                elif math.isinf(value_55):
                                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                else:
                                    value_55 = int(value_55)
                                value_56 = int(value_55) & ((1 << 64) - 1)
                                if value_56 < 0 or value_56 >= len(value_53.cells):
                                    raise PortableFault(1, None)
                                value_57 = value_53.cells[value_56].get()
                                value_58 = value_51 != value_57
                                if value_58:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_59 = local_t2p_l11957_d87472e3bb_30
                                value_60 = value_59 + 1.0
                                local_t2p_l11957_d87472e3bb_30 = value_60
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
                value_61 = None
                try:
                    value_63 = local_t2p_l11953_f4350f8094_0.get()
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                value_66 = local_t2p_l11953_f4350f8094_0.get()
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                value_69 = local_t2p_l11956_81de7b7498_12
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = len(value_70.cells)
                value_72 = int(value_71) & ((1 << 64) - 1)
                value_73 = float(value_72)
                value_74 = value_68 + value_73
                if value_61 is not None:
                    raise value_61
                value_62._cell(1).value = value_74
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

_linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d = False
def fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d"
    global _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: direct eval requires an admitted expression")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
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

_linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b = False
def fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b(state, local_t2p_l11958_e2bf4d8589_0, local_t2p_l11959_c5aa5c38fd_1):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b"
    global _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b = True
    with state._heap.frame(state, (local_t2p_l11958_e2bf4d8589_0, local_t2p_l11959_c5aa5c38fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11959_c5aa5c38fd_1.get()
                value_4 = value_3 == 39.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l11959_c5aa5c38fd_1.get()
                    value_7 = value_6 == 34.0
                    value_5 = value_7
                if value_5:
                    try:
                        value_8 = None
                        try:
                            value_10 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_9 = value_11
                        except PortableFault as value_12:
                            value_8 = value_12
                            value_9 = None
                        value_13 = local_t2p_l11958_e2bf4d8589_0.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                        value_16 = value_15 + 1.0
                        if value_8 is not None:
                            raise value_8
                        value_9._cell(1).value = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_17 = local_t2p_l11958_e2bf4d8589_0.get()
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        local_t2p_l11960_5120bebcc7_19 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_21 = local_t2p_l11958_e2bf4d8589_0.get()
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                value_24 = local_t2p_l11958_e2bf4d8589_0.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = len(value_27.cells)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                value_30 = float(value_29)
                                value_31 = value_23 < value_30
                                value_32 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_32:
                                break
                            try:
                                try:
                                    value_33 = local_t2p_l11958_e2bf4d8589_0.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l11958_e2bf4d8589_0.get()
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                    value_40 = value_39
                                    if math.isnan(value_40):
                                        value_40 = 0
                                    elif math.isinf(value_40):
                                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                    else:
                                        value_40 = int(value_40)
                                    value_41 = int(value_40) & ((1 << 64) - 1)
                                    if value_41 < 0 or value_41 >= len(value_36.cells):
                                        raise PortableFault(1, None)
                                    value_42 = value_36.cells[value_41].get()
                                    local_t2p_l11961_297751056e_42 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l11961_297751056e_42
                                    value_45 = local_t2p_l11959_c5aa5c38fd_1.get()
                                    value_46 = value_44 == value_45
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l11960_5120bebcc7_19, local_t2p_l11961_297751056e_42
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_48 = local_t2p_l11958_e2bf4d8589_0.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                                    _stmt_stack[-1].append(value_50)
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l11960_5120bebcc7_19
                                                    value_53 = value_52
                                                    if math.isnan(value_53):
                                                        value_53 = 0
                                                    elif math.isinf(value_53):
                                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                    else:
                                                        value_53 = int(value_53)
                                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                                    value_55 = local_t2p_l11958_e2bf4d8589_0.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    if value_55 is None:
                                                        raise PortableFault(1, None)
                                                    value_56 = value_55.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                                    value_58 = value_57
                                                    if math.isnan(value_58):
                                                        value_58 = 0
                                                    elif math.isinf(value_58):
                                                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                                    else:
                                                        value_58 = int(value_58)
                                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                                    if value_54 < 0 or value_59 < value_54 or value_59 > len(value_51.cells):
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_60 = _roots.keep(bytearray())
                                                    for value_61 in range(value_54, value_59):
                                                        value_62 = _roots.keep(value_51.cells[value_61].get())
                                                        if not (0 <= value_62 <= 65535) or int(value_62) != value_62:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_63 = int(value_62)
                                                        value_60.append(value_63 & 255)
                                                        value_60.append(value_63 >> 8)
                                                    try:
                                                        value_64 = value_60.decode('utf-16-le')
                                                    except UnicodeDecodeError:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_65 = value_64
                                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                                    _stmt_stack[-1].append(value_66)
                                                    state._heap.poll()
                                                    local_t2p_l11962_435540cd67_66 = value_66
                                                    _roots.scopes[-1].append(local_t2p_l11962_435540cd67_66)
                                                try:
                                                    value_68 = None
                                                    try:
                                                        value_70 = local_t2p_l11958_e2bf4d8589_0.get()
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        value_69 = value_71
                                                    except PortableFault as value_72:
                                                        value_68 = value_72
                                                        value_69 = None
                                                    value_73 = local_t2p_l11958_e2bf4d8589_0.get()
                                                    if value_73 is None:
                                                        raise PortableFault(1, None)
                                                    value_74 = value_73.get()
                                                    value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                                    value_76 = value_75 + 1.0
                                                    if value_68 is not None:
                                                        raise value_68
                                                    value_69._cell(1).value = value_76
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l11962_435540cd67_66
                                                    value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                    _stmt_stack[-1].append(value_78)
                                                    _roots.operands[0].append(value_78)
                                                    return (value_78,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        _forwarded = value_47()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l11961_297751056e_42
                                    value_80 = value_79 == 92.0
                                    value_81 = value_80
                                    if not value_80:
                                        value_82 = local_t2p_l11961_297751056e_42
                                        value_83 = value_82 == 10.0
                                        value_81 = value_83
                                    value_84 = value_81
                                    if not value_81:
                                        value_85 = local_t2p_l11961_297751056e_42
                                        value_86 = value_85 == 13.0
                                        value_84 = value_86
                                    if value_84:
                                        def value_87():
                                            nonlocal local_t2p_l11960_5120bebcc7_19, local_t2p_l11961_297751056e_42
                                            _stmt_stack.append([])
                                            try:
                                                value_88 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                                                _stmt_stack[-1].append(value_88)
                                                _roots.operands[0].append(value_88)
                                                return (value_88,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_87()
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
                                try:
                                    value_89 = None
                                    try:
                                        value_91 = local_t2p_l11958_e2bf4d8589_0.get()
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        value_90 = value_92
                                    except PortableFault as value_93:
                                        value_89 = value_93
                                        value_90 = None
                                    value_94 = local_t2p_l11958_e2bf4d8589_0.get()
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                    value_97 = value_96 + 1.0
                                    if value_89 is not None:
                                        raise value_89
                                    value_90._cell(1).value = value_97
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
                        value_98 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        _stmt_stack[-1].append(value_98)
                        _roots.operands[0].append(value_98)
                        return value_98
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_99 = local_t2p_l11958_e2bf4d8589_0.get()
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                local_t2p_l11963_5330601617_101 = value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_103 = local_t2p_l11958_e2bf4d8589_0.get()
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103.get()
                        value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                        value_106 = local_t2p_l11958_e2bf4d8589_0.get()
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        value_110 = len(value_109.cells)
                        value_111 = int(value_110) & ((1 << 64) - 1)
                        value_112 = float(value_111)
                        value_113 = value_105 < value_112
                        value_114 = value_113
                        if value_113:
                            value_115 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117.get()
                            value_119 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_121 = (value_120._fields[1].get() if value_120._addressed & (1 << 1) else value_120._fields[1])
                            value_122 = value_121
                            if math.isnan(value_122):
                                value_122 = 0
                            elif math.isinf(value_122):
                                value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                            else:
                                value_122 = int(value_122)
                            value_123 = int(value_122) & ((1 << 64) - 1)
                            if value_123 < 0 or value_123 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_124 = value_118.cells[value_123].get()
                            value_125 = value_124 >= 48.0
                            value_114 = value_125
                        value_126 = value_114
                        if value_114:
                            value_127 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127.get()
                            value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_131 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                            value_134 = value_133
                            if math.isnan(value_134):
                                value_134 = 0
                            elif math.isinf(value_134):
                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                            else:
                                value_134 = int(value_134)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            if value_135 < 0 or value_135 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_136 = value_130.cells[value_135].get()
                            value_137 = value_136 <= 57.0
                            value_126 = value_137
                        value_138 = value_126
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_138:
                        break
                    try:
                        try:
                            value_139 = None
                            try:
                                value_141 = local_t2p_l11958_e2bf4d8589_0.get()
                                if value_141 is None:
                                    raise PortableFault(1, None)
                                value_142 = value_141.get()
                                value_140 = value_142
                            except PortableFault as value_143:
                                value_139 = value_143
                                value_140 = None
                            value_144 = local_t2p_l11958_e2bf4d8589_0.get()
                            if value_144 is None:
                                raise PortableFault(1, None)
                            value_145 = value_144.get()
                            value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                            value_147 = value_146 + 1.0
                            if value_139 is not None:
                                raise value_139
                            value_140._cell(1).value = value_147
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
                value_148 = local_t2p_l11963_5330601617_101
                value_149 = local_t2p_l11958_e2bf4d8589_0.get()
                _stmt_stack[-1].append(value_149)
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _stmt_stack[-1].append(value_150)
                value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                value_152 = value_148 == value_151
                value_153 = value_152
                if not value_152:
                    value_154 = local_t2p_l11959_c5aa5c38fd_1.get()
                    value_155 = value_154 == 48.0
                    value_156 = value_155
                    if value_155:
                        value_157 = local_t2p_l11958_e2bf4d8589_0.get()
                        _stmt_stack[-1].append(value_157)
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                        value_160 = local_t2p_l11963_5330601617_101
                        value_161 = value_160 + 1.0
                        value_162 = value_159 > value_161
                        value_156 = value_162
                    value_153 = value_156
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_163 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        _stmt_stack[-1].append(value_163)
                        _roots.operands[0].append(value_163)
                        return value_163
                    except (_Return, _Thrown) as _stmt_error:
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
                value_164 = local_t2p_l11958_e2bf4d8589_0.get()
                _stmt_stack[-1].append(value_164)
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                _stmt_stack[-1].append(value_165)
                value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                _stmt_stack[-1].append(value_166)
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l11963_5330601617_101
                value_169 = value_168
                if math.isnan(value_169):
                    value_169 = 0
                elif math.isinf(value_169):
                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                else:
                    value_169 = int(value_169)
                value_170 = int(value_169) & ((1 << 64) - 1)
                value_171 = local_t2p_l11958_e2bf4d8589_0.get()
                _stmt_stack[-1].append(value_171)
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                _stmt_stack[-1].append(value_172)
                value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                if value_170 < 0 or value_175 < value_170 or value_175 > len(value_167.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_176 = _roots.keep(bytearray())
                for value_177 in range(value_170, value_175):
                    value_178 = _roots.keep(value_167.cells[value_177].get())
                    if not (0 <= value_178 <= 65535) or int(value_178) != value_178:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_179 = int(value_178)
                    value_176.append(value_179 & 255)
                    value_176.append(value_179 >> 8)
                try:
                    value_180 = value_176.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_181 = value_180
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                _stmt_stack[-1].append(value_182)
                state._heap.poll()
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_183)
                value_185 = value_184
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_185,))
                _stmt_stack[-1].append(value_186)
                state._heap.poll()
                _roots.operands[0].append(value_186)
                return value_186
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, local_t2p_l11964_72e893ee5a_0, local_t2p_l11965_e094e10b98_1, local_t2p_l11966_a21bdec6ec_2, local_t2p_l11967_8a07314153_3, local_t2p_l11968_b6b440bf93_4):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b"
    with state._heap.frame(state, (local_t2p_l11964_72e893ee5a_0, local_t2p_l11965_e094e10b98_1, local_t2p_l11966_a21bdec6ec_2, local_t2p_l11967_8a07314153_3, local_t2p_l11968_b6b440bf93_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l11969_98c0aec36c_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l11969_98c0aec36c_6)
                    value_9 = value_8
                local_t2p_l11970_e8a252193d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11970_e8a252193d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l11964_72e893ee5a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11967_8a07314153_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_12, value_14)
                value_16 = not (value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_17 = True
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
                                    value_18 = local_t2p_l11970_e8a252193d_9
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l11964_72e893ee5a_0.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l11965_e094e10b98_1.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = local_t2p_l11966_a21bdec6ec_2.get()
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l11968_b6b440bf93_4.get()
                                    value_27 = value_26 + 1.0
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_21, value_23, value_25, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = value_19.capacity
                                    try:
                                        value_19.cells.append(_Cell(value_29))
                                        value_31 = len(value_19.cells)
                                        value_19.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                                        if value_19.capacity != value_30:
                                            value_19.owner = object()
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
                                    value_32 = local_t2p_l11964_72e893ee5a_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l11967_8a07314153_3.get()
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_33, value_35)
                                    if value_36:
                                        def value_37():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_37()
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
                                    value_38 = local_t2p_l11964_72e893ee5a_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(44.0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_39, value_40)
                                    value_42 = not (value_41)
                                    if value_42:
                                        def value_43():
                                            with _roots.heap.statement_context:
                                                value_44 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                                                _stmt_stack[-1].append(value_44)
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_43()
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
                                    value_45 = local_t2p_l11964_72e893ee5a_0.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l11967_8a07314153_3.get()
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_46, value_48)
                                    if value_49:
                                        def value_50():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_50()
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
                value_51 = local_t2p_l11970_e8a252193d_9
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

_linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e = False
def fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e(state, local_t2p_l11971_034900ad9d_0, local_t2p_l11972_bbffe97b9e_1, local_t2p_l11973_84bb04140d_2, local_t2p_l11974_b9a5466cdd_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e"
    global _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e = True
    with state._heap.frame(state, (local_t2p_l11971_034900ad9d_0, local_t2p_l11972_bbffe97b9e_1, local_t2p_l11973_84bb04140d_2, local_t2p_l11974_b9a5466cdd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                local_t2p_l11975_b37888a74a_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                local_t2p_l11976_8226e8ae8e_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l11971_034900ad9d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_10)
                local_t2p_l11977_4f72c246d4_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l11971_034900ad9d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(40.0)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_14, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l11971_034900ad9d_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l11972_bbffe97b9e_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11973_84bb04140d_2.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l11974_b9a5466cdd_3.get()
                        value_24 = value_23 + 1.0
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_18, value_20, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l11971_034900ad9d_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(41.0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_28, value_29)
                        value_31 = not (value_30)
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_32 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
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
                        value_33 = local_t2p_l11971_034900ad9d_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_34)
                        value_36 = value_35 == 40.0
                        value_37 = value_36
                        if not value_36:
                            value_38 = local_t2p_l11971_034900ad9d_0.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("?.(")
                            _stmt_stack[-1].append(value_40)
                            value_41 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_39, value_40)
                            value_37 = value_41
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_42 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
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
                else:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l11971_034900ad9d_0.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(91.0)
                        _stmt_stack[-1].append(value_45)
                        value_46 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_44, value_45)
                        if value_46:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l11971_034900ad9d_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l11972_bbffe97b9e_1.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l11973_84bb04140d_2.get()
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(93.0)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l11974_b9a5466cdd_3.get()
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, value_48, value_50, value_52, value_53, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l11978_b41a500eb2_56 = _roots.bind(_Cell(value_56))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l11973_84bb04140d_2.get()
                                    if value_58:
                                        def value_59():
                                            nonlocal local_t2p_l11977_4f72c246d4_11
                                            _stmt_stack.append([])
                                            try:
                                                value_60 = local_t2p_l11978_b41a500eb2_56.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_61)
                                                _stmt_stack[-1].append(value_62)
                                                local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_62)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_59()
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
                                value_63 = local_t2p_l11977_4f72c246d4_11
                                value_64 = value_63 == 39.0
                                value_65 = value_64
                                if not value_64:
                                    value_66 = local_t2p_l11977_4f72c246d4_11
                                    value_67 = value_66 == 34.0
                                    value_65 = value_67
                                value_68 = value_65
                                if not value_65:
                                    value_69 = local_t2p_l11977_4f72c246d4_11
                                    value_70 = value_69 >= 48.0
                                    value_71 = value_70
                                    if value_70:
                                        value_72 = local_t2p_l11977_4f72c246d4_11
                                        value_73 = value_72 <= 57.0
                                        value_71 = value_73
                                    value_68 = value_71
                                if value_68:
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = local_t2p_l11971_034900ad9d_0.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l11977_4f72c246d4_11
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b(state, value_75, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_78)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_79 = local_t2p_l11971_034900ad9d_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_80)
                                        local_t2p_l11979_a1d52fb37b_81 = value_81
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_83 = local_t2p_l11979_a1d52fb37b_81
                                        value_84 = value_83 == ""
                                        value_85 = value_84
                                        if not value_84:
                                            value_86 = local_t2p_l11979_a1d52fb37b_81
                                            value_87 = value_86 == "arguments"
                                            value_85 = value_87
                                        value_88 = value_85
                                        if not value_85:
                                            value_89 = local_t2p_l11979_a1d52fb37b_81
                                            value_90 = value_89 == "eval"
                                            value_88 = value_90
                                        if value_88:
                                            def value_91():
                                                nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11979_a1d52fb37b_81
                                                _stmt_stack.append([])
                                                try:
                                                    value_92 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                                                    _stmt_stack[-1].append(value_92)
                                                    _roots.operands[0].append(value_92)
                                                    return (value_92,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_91()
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
                                        value_93 = local_t2p_l11979_a1d52fb37b_81
                                        value_94 = value_93 == "true"
                                        value_95 = value_94
                                        if not value_94:
                                            value_96 = local_t2p_l11979_a1d52fb37b_81
                                            value_97 = value_96 == "false"
                                            value_95 = value_97
                                        if value_95:
                                            def value_98():
                                                nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11979_a1d52fb37b_81
                                                _stmt_stack.append([])
                                                try:
                                                    value_99 = local_t2p_l11979_a1d52fb37b_81
                                                    value_100 = value_99 == "true"
                                                    value_101 = value_100
                                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                                    _stmt_stack[-1].append(value_102)
                                                    state._heap.poll()
                                                    local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_102)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_98()
                                        else:
                                            def value_103():
                                                nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11979_a1d52fb37b_81
                                                with _roots.heap.statement_context:
                                                    value_104 = local_t2p_l11979_a1d52fb37b_81
                                                    value_105 = value_104 == "null"
                                                    if value_105:
                                                        with _roots.heap.statement_context:
                                                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_106)
                                                            state._heap.poll()
                                                            local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_106)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_107 = local_t2p_l11979_a1d52fb37b_81
                                                            value_108 = value_107 == "this"
                                                            if value_108:
                                                                try:
                                                                    value_109 = local_t2p_l11972_bbffe97b9e_1.get()
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                                                                    value_112 = _storage._copy_722c8d56560652(value_111, False)
                                                                    local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_112)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_113 = local_t2p_l11973_84bb04140d_2.get()
                                                                    if value_113:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_114 = local_t2p_l11972_bbffe97b9e_1.get()
                                                                                _stmt_stack[-1].append(value_114)
                                                                                value_115 = _Cell(value_114)
                                                                                _stmt_stack[-1].append(value_115)
                                                                                value_116 = local_t2p_l11979_a1d52fb37b_81
                                                                                value_117 = _Cell(value_116)
                                                                                _stmt_stack[-1].append(value_117)
                                                                                value_118 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_115, value_117)
                                                                                _stmt_stack[-1].append(value_118)
                                                                                local_t2p_l11980_3cd9fd8028_118 = value_118
                                                                                _roots.scopes[-1].append(local_t2p_l11980_3cd9fd8028_118)
                                                                            try:
                                                                                value_120 = local_t2p_l11980_3cd9fd8028_118
                                                                                if value_120 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_121 = value_120.get()
                                                                                value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                                                                                value_123 = _storage._copy_722c8d56560652(value_122, False)
                                                                                local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_123)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            try:
                                                                                value_124 = local_t2p_l11980_3cd9fd8028_118
                                                                                if value_124 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_125 = value_124.get()
                                                                                value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                                                                                value_127 = _storage._copy_722c8d56560652(value_126, False)
                                                                                local_t2p_l11976_8226e8ae8e_7.value = _storage._store_722c8d56560652(local_t2p_l11976_8226e8ae8e_7.value, value_127)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                            value_103()
            try:
                value_128 = local_t2p_l11973_84bb04140d_2.get()
                value_129 = not (value_128)
                local_t2p_l11981_9f2023f6c3_129 = value_129
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_131 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_131:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l11971_034900ad9d_0.get()
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell("?.")
                            _stmt_stack[-1].append(value_134)
                            value_135 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_133, value_134)
                            local_t2p_l11982_77dad18a91_135 = value_135
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_137 = local_t2p_l11982_77dad18a91_135
                            value_138 = value_137
                            if value_137:
                                value_139 = local_t2p_l11975_b37888a74a_5.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _storage._read_tag_722c8d56560652(value_139, _roots.operands[-1])
                                value_141 = value_140 == 0
                                value_142 = value_141
                                if not value_141:
                                    value_143 = local_t2p_l11975_b37888a74a_5.get()
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _storage._read_tag_722c8d56560652(value_143, _roots.operands[-1])
                                    value_145 = value_144 == 1
                                    value_142 = value_145
                                value_138 = value_142
                            if value_138:
                                try:
                                    local_t2p_l11981_9f2023f6c3_129 = True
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
                            value_146 = local_t2p_l11971_034900ad9d_0.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(40.0)
                            _stmt_stack[-1].append(value_148)
                            value_149 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_147, value_148)
                            if value_149:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_150 = local_t2p_l11971_034900ad9d_0.get()
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = local_t2p_l11972_bbffe97b9e_1.get()
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l11981_9f2023f6c3_129
                                        value_155 = not (value_154)
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(41.0)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l11974_b9a5466cdd_3.get()
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, value_151, value_153, value_156, value_157, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        local_t2p_l11983_2e298fb5b6_160 = _roots.bind(_Cell(value_160))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_162 = local_t2p_l11981_9f2023f6c3_129
                                        value_163 = not (value_162)
                                        if value_163:
                                            def value_164():
                                                nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11981_9f2023f6c3_129, local_t2p_l11982_77dad18a91_135
                                                _stmt_stack.append([])
                                                try:
                                                    value_165 = local_t2p_l11975_b37888a74a_5.get()
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = _storage._copy_722c8d56560652(value_165, False)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = local_t2p_l11976_8226e8ae8e_7.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _storage._copy_722c8d56560652(value_168, False)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = local_t2p_l11983_2e298fb5b6_160.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_167, value_170, value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_173)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_164()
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
                                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_174)
                                        state._heap.poll()
                                        local_t2p_l11976_8226e8ae8e_7.value = _storage._store_722c8d56560652(local_t2p_l11976_8226e8ae8e_7.value, value_174)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    value_175 = local_t2p_l11982_77dad18a91_135
                                    value_176 = value_175
                                    if not value_175:
                                        value_177 = local_t2p_l11971_034900ad9d_0.get()
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = _Cell(46.0)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_178, value_179)
                                        value_176 = value_180
                                    if value_176:
                                        def value_181():
                                            nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11981_9f2023f6c3_129, local_t2p_l11982_77dad18a91_135
                                            _stmt_stack.append([])
                                            try:
                                                value_182 = local_t2p_l11971_034900ad9d_0.get()
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_183)
                                                local_t2p_l11984_4d5f05fa66_184 = value_184
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_186 = local_t2p_l11984_4d5f05fa66_184
                                                value_187 = value_186 == ""
                                                if value_187:
                                                    with _roots.heap.statement_context:
                                                        value_188 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                                                        _stmt_stack[-1].append(value_188)
                                                        _roots.operands[0].append(value_188)
                                                        return (value_188,)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_189 = local_t2p_l11981_9f2023f6c3_129
                                                value_190 = not (value_189)
                                                if value_190:
                                                    try:
                                                        value_191 = local_t2p_l11975_b37888a74a_5.get()
                                                        value_192 = _storage._copy_722c8d56560652(value_191, False)
                                                        local_t2p_l11976_8226e8ae8e_7.value = _storage._store_722c8d56560652(local_t2p_l11976_8226e8ae8e_7.value, value_192)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_193 = local_t2p_l11976_8226e8ae8e_7.get()
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell(value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = local_t2p_l11984_4d5f05fa66_184
                                                        value_197 = _Cell(value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, value_197)
                                                        _stmt_stack[-1].append(value_198)
                                                        local_t2p_l11975_b37888a74a_5.value = _storage._store_722c8d56560652(local_t2p_l11975_b37888a74a_5.value, value_198)
                                                else:
                                                    pass
                                        _forwarded = value_181()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_199():
                                            nonlocal local_t2p_l11977_4f72c246d4_11, local_t2p_l11981_9f2023f6c3_129, local_t2p_l11982_77dad18a91_135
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
                                        value_199()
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
                value_200 = local_t2p_l11981_9f2023f6c3_129
                if value_200:
                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_202)
                    state._heap.poll()
                    value_201 = value_202
                else:
                    value_203 = local_t2p_l11975_b37888a74a_5.get()
                    _stmt_stack[-1].append(value_203)
                    value_204 = _storage._copy_722c8d56560652(value_203, False)
                    _stmt_stack[-1].append(value_204)
                    value_201 = value_204
                _roots.operands[0].append(value_201)
                return value_201
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba = False
def fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, local_t2p_l11985_369e22cd37_0, local_t2p_l11986_b523d9cc11_1, local_t2p_l11987_8a7910c054_2, local_t2p_l11988_4ce48ed7b2_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba"
    global _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba = True
    with state._heap.frame(state, (local_t2p_l11985_369e22cd37_0, local_t2p_l11986_b523d9cc11_1, local_t2p_l11987_8a7910c054_2, local_t2p_l11988_4ce48ed7b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11988_4ce48ed7b2_3.get()
                value_6 = value_5 > 32.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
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
                value_8 = local_t2p_l11985_369e22cd37_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(33.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_9, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l11985_369e22cd37_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l11986_b523d9cc11_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l11987_8a7910c054_2.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l11988_4ce48ed7b2_3.get()
                        value_19 = value_18 + 1.0
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_13, value_15, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22)
                        value_24 = not (value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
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
                value_27 = local_t2p_l11985_369e22cd37_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11986_b523d9cc11_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11987_8a7910c054_2.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11988_4ce48ed7b2_3.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e(state, value_28, value_30, value_32, value_34)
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

_linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6 = False
def fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, local_t2p_l11989_e8102bcca0_0, local_t2p_l11990_ceef12d4c8_1, local_t2p_l11991_0f0dd088f7_2, local_t2p_l11992_7ec9dab24d_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6"
    global _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6 = True
    with state._heap.frame(state, (local_t2p_l11989_e8102bcca0_0, local_t2p_l11990_ceef12d4c8_1, local_t2p_l11991_0f0dd088f7_2, local_t2p_l11992_7ec9dab24d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11989_e8102bcca0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l11990_ceef12d4c8_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11991_0f0dd088f7_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11992_7ec9dab24d_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11993_466a8c98df_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l11989_e8102bcca0_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(43.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_16, value_17)
                        value_19 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_19:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l11989_e8102bcca0_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l11990_ceef12d4c8_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l11991_0f0dd088f7_2.get()
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l11992_7ec9dab24d_3.get()
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_21, value_23, value_25, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l11994_63c1cab856_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l11994_63c1cab856_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l11991_0f0dd088f7_2.get()
                                if value_30:
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l11993_466a8c98df_13.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l11994_63c1cab856_28
                                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_33, value_36)
                                        _stmt_stack[-1].append(value_37)
                                        local_t2p_l11993_466a8c98df_13.value = _storage._store_722c8d56560652(local_t2p_l11993_466a8c98df_13.value, value_37)
                                    except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l11993_466a8c98df_13.get()
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc = False
def fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, local_t2p_l11995_4b6289910a_0, local_t2p_l11996_4aa5023a93_1, local_t2p_l11997_8b1fce64d0_2, local_t2p_l11998_6df7190591_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc"
    global _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc = True
    with state._heap.frame(state, (local_t2p_l11995_4b6289910a_0, local_t2p_l11996_4aa5023a93_1, local_t2p_l11997_8b1fce64d0_2, local_t2p_l11998_6df7190591_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11995_4b6289910a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l11996_4aa5023a93_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11997_8b1fce64d0_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11998_6df7190591_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11999_0ccb4b19c9_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_15 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l11995_4b6289910a_0.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("===")
                                _stmt_stack[-1].append(value_18)
                                value_19 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_17, value_18)
                                local_t2p_l12000_52132e6535_19 = value_19
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l12000_52132e6535_19
                                value_22 = not (value_21)
                                value_23 = value_22
                                if value_22:
                                    value_24 = local_t2p_l11995_4b6289910a_0.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("!==")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_25, value_26)
                                    value_28 = not (value_27)
                                    value_23 = value_28
                                if value_23:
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
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l11995_4b6289910a_0.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l11996_4aa5023a93_1.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l11997_8b1fce64d0_2.get()
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l11998_6df7190591_3.get()
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, value_30, value_32, value_34, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l12001_2d72188894_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l12001_2d72188894_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l11997_8b1fce64d0_2.get()
                                if value_39:
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = local_t2p_l11999_0ccb4b19c9_13.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l12001_2d72188894_37
                                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_45)
                                        value_47 = local_t2p_l12000_52132e6535_19
                                        value_48 = value_46 == value_47
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        state._heap.poll()
                                        local_t2p_l11999_0ccb4b19c9_13.value = _storage._store_722c8d56560652(local_t2p_l11999_0ccb4b19c9_13.value, value_50)
                                    except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l11999_0ccb4b19c9_13.get()
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _roots.operands[0].append(value_52)
                return value_52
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

_linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4 = False
def fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, local_t2p_l12002_0b24c018fd_0, local_t2p_l12003_c48a100425_1, local_t2p_l12004_48d9038cf6_2, local_t2p_l12005_1d8cd35596_3, local_t2p_l12006_2377b24406_4):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4"
    global _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4 = True
    with state._heap.frame(state, (local_t2p_l12002_0b24c018fd_0, local_t2p_l12003_c48a100425_1, local_t2p_l12004_48d9038cf6_2, local_t2p_l12005_1d8cd35596_3, local_t2p_l12006_2377b24406_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l12006_2377b24406_4.get()
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                local_t2p_l12007_ebb30b2102_7 = _roots.bind(_Cell(value_7))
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
                        value_9 = local_t2p_l12002_0b24c018fd_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("&&")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_10, value_11)
                        value_13 = value_12
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_13:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l12004_48d9038cf6_2.get()
                                value_15 = value_14
                                if value_14:
                                    value_16 = local_t2p_l12007_ebb30b2102_7.get()
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18)
                                    value_15 = value_19
                                local_t2p_l12008_e0b74f9a61_19 = value_15
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l12002_0b24c018fd_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l12003_c48a100425_1.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l12008_e0b74f9a61_19
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l12005_1d8cd35596_3.get()
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_22, value_24, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l12009_ef2176f9bf_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l12009_ef2176f9bf_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l12008_e0b74f9a61_19
                                if value_31:
                                    try:
                                        value_32 = local_t2p_l12009_ef2176f9bf_29
                                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                                        local_t2p_l12007_ebb30b2102_7.value = _storage._store_722c8d56560652(local_t2p_l12007_ebb30b2102_7.value, value_33)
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
                value_34 = local_t2p_l12007_ebb30b2102_7.get()
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d = False
def fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, local_t2p_l12010_201c8d08e1_0, local_t2p_l12011_a4d3669277_1, local_t2p_l12012_804da91e3c_2, local_t2p_l12013_3e54f0f6cc_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d"
    global _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d = True
    with state._heap.frame(state, (local_t2p_l12010_201c8d08e1_0, local_t2p_l12011_a4d3669277_1, local_t2p_l12012_804da91e3c_2, local_t2p_l12013_3e54f0f6cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l12011_a4d3669277_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l12012_804da91e3c_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l12013_3e54f0f6cc_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l12014_d5ce979cf8_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("??")
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_16, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_19 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_19:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = local_t2p_l12012_804da91e3c_2.get()
                                        value_21 = value_20
                                        if value_20:
                                            value_22 = local_t2p_l12014_d5ce979cf8_13.get()
                                            value_23 = _storage._read_tag_722c8d56560652(value_22, None)
                                            value_24 = value_23 == 0
                                            value_25 = value_24
                                            if not value_24:
                                                value_26 = local_t2p_l12014_d5ce979cf8_13.get()
                                                value_27 = _storage._read_tag_722c8d56560652(value_26, None)
                                                value_28 = value_27 == 1
                                                value_25 = value_28
                                            value_21 = value_25
                                        local_t2p_l12015_892033a4ac_28 = value_21
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l12010_201c8d08e1_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l12011_a4d3669277_1.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l12015_892033a4ac_28
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l12013_3e54f0f6cc_3.get()
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_31, value_33, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l12016_42f06e394f_38 = _roots.bind(_Cell(value_38))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = local_t2p_l12015_892033a4ac_28
                                        if value_40:
                                            def value_41():
                                                nonlocal local_t2p_l12015_892033a4ac_28
                                                try:
                                                    value_42 = local_t2p_l12016_42f06e394f_38.get()
                                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                                    local_t2p_l12014_d5ce979cf8_13.value = _storage._store_722c8d56560652(local_t2p_l12014_d5ce979cf8_13.value, value_43)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_41()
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
                                        value_44 = local_t2p_l12010_201c8d08e1_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell("??")
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_45, value_46)
                                        value_48 = not (value_47)
                                        if value_48:
                                            def value_49():
                                                nonlocal local_t2p_l12015_892033a4ac_28
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_49()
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l12010_201c8d08e1_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12011_a4d3669277_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12012_804da91e3c_2.get()
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12013_3e54f0f6cc_3.get()
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12014_d5ce979cf8_13.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, value_51, value_53, value_55, value_57, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l12014_d5ce979cf8_13.value = _storage._store_722c8d56560652(local_t2p_l12014_d5ce979cf8_13.value, value_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l12010_201c8d08e1_0.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell("||")
                                _stmt_stack[-1].append(value_64)
                                value_65 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_63, value_64)
                                value_66 = value_65
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_66:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_67 = local_t2p_l12012_804da91e3c_2.get()
                                        value_68 = value_67
                                        if value_67:
                                            value_69 = local_t2p_l12014_d5ce979cf8_13.get()
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _storage._copy_722c8d56560652(value_69, False)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71)
                                            value_73 = not (value_72)
                                            value_68 = value_73
                                        local_t2p_l12017_25d0ca82fe_73 = value_68
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_75 = local_t2p_l12010_201c8d08e1_0.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l12011_a4d3669277_1.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l12017_25d0ca82fe_73
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l12013_3e54f0f6cc_3.get()
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l12010_201c8d08e1_0.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = local_t2p_l12011_a4d3669277_1.get()
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l12017_25d0ca82fe_73
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l12013_3e54f0f6cc_3.get()
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_84, value_86, value_88, value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, value_76, value_78, value_80, value_82, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        local_t2p_l12018_993d675970_93 = _roots.bind(_Cell(value_93))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_95 = local_t2p_l12017_25d0ca82fe_73
                                        if value_95:
                                            def value_96():
                                                nonlocal local_t2p_l12017_25d0ca82fe_73
                                                try:
                                                    value_97 = local_t2p_l12018_993d675970_93.get()
                                                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                                                    local_t2p_l12014_d5ce979cf8_13.value = _storage._store_722c8d56560652(local_t2p_l12014_d5ce979cf8_13.value, value_98)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_96()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(63.0)
                _stmt_stack[-1].append(value_101)
                value_102 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_100, value_101)
                value_103 = not (value_102)
                if value_103:
                    try:
                        value_104 = local_t2p_l12014_d5ce979cf8_13.get()
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _roots.operands[0].append(value_105)
                        return value_105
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
                value_106 = local_t2p_l12012_804da91e3c_2.get()
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l12014_d5ce979cf8_13.get()
                    _stmt_stack[-1].append(value_108)
                    value_109 = _storage._copy_722c8d56560652(value_108, False)
                    _stmt_stack[-1].append(value_109)
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110)
                    value_107 = value_111
                local_t2p_l12019_7cd9dceecd_111 = value_107
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l12011_a4d3669277_1.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l12019_7cd9dceecd_111
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l12013_3e54f0f6cc_3.get()
                value_120 = value_119 + 1.0
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_114, value_116, value_118, value_121)
                _stmt_stack[-1].append(value_122)
                local_t2p_l12020_2b27137d5c_122 = value_122
                _roots.scopes[-1].append(local_t2p_l12020_2b27137d5c_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(58.0)
                _stmt_stack[-1].append(value_126)
                value_127 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_125, value_126)
                value_128 = not (value_127)
                if value_128:
                    _stmt_stack.append([])
                    try:
                        value_129 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        _stmt_stack[-1].append(value_129)
                        _roots.operands[0].append(value_129)
                        return value_129
                    except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l12010_201c8d08e1_0.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l12011_a4d3669277_1.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l12012_804da91e3c_2.get()
                value_135 = value_134
                if value_134:
                    value_136 = local_t2p_l12019_7cd9dceecd_111
                    value_137 = not (value_136)
                    value_135 = value_137
                value_138 = _Cell(value_135)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l12013_3e54f0f6cc_3.get()
                value_140 = value_139 + 1.0
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_131, value_133, value_138, value_141)
                _stmt_stack[-1].append(value_142)
                local_t2p_l12021_e17bb32bd3_142 = value_142
                _roots.scopes[-1].append(local_t2p_l12021_e17bb32bd3_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = local_t2p_l12019_7cd9dceecd_111
                if value_144:
                    value_146 = local_t2p_l12020_2b27137d5c_122
                    value_147 = _storage._copy_722c8d56560652(value_146, False)
                    _stmt_stack[-1].append(value_147)
                    value_145 = value_147
                else:
                    value_148 = local_t2p_l12021_e17bb32bd3_142
                    value_149 = _storage._copy_722c8d56560652(value_148, False)
                    _stmt_stack[-1].append(value_149)
                    value_145 = value_149
                _roots.operands[0].append(value_145)
                return value_145
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d = False
def fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d(state, local_t2p_l12022_ecc657a705_0, local_t2p_l12023_e8ca29bb38_1):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d"
    global _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d = True
    with state._heap.frame(state, (local_t2p_l12022_ecc657a705_0, local_t2p_l12023_e8ca29bb38_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l12023_e8ca29bb38_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 4
                if value_5:
                    try:
                        value_6 = local_t2p_l12023_e8ca29bb38_1.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _roots.operands[0].append(value_7)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_8 = local_t2p_l12023_e8ca29bb38_1.get()
                                if value_8.tag != 4:
                                    raise PortableFault(1, None)
                                value_9 = value_8._read(0)
                                value_10 = value_9.encode('utf-16-le')
                                def value_11(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_12 = value_11(value_10)
                                local_t2p_l12024_b94bc71107_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l12024_b94bc71107_12)
                            value_15 = value_14
                        value_16 = _roots.keep(Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_15, 0.0))
                        local_t2p_l12025_6a07e2649a_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l12025_6a07e2649a_16)
                    value_19 = value_18
                local_t2p_l12026_da3051e23e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l12026_da3051e23e_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l12026_da3051e23e_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_22)
                value_24 = value_23 < 0.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_25)
                        state._heap.poll()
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
                value_26 = local_t2p_l12026_da3051e23e_19
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l12022_ecc657a705_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_27, value_29, value_30, value_31)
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
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l12026_da3051e23e_19
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_34)
                value_36 = value_35 >= 0.0
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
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
            try:
                value_38 = None
                try:
                    value_40 = local_t2p_l12026_da3051e23e_19
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                if value_38 is not None:
                    raise value_38
                value_39._cell(1).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l12026_da3051e23e_19
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12022_ecc657a705_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_44, value_46, value_47, value_48)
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

_linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393 = False
def fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393(state, local_t2p_l12027_7763934226_0, local_t2p_l12028_c9f6bb5098_1):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393"
    global _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393 = True
    with state._heap.frame(state, (local_t2p_l12027_7763934226_0, local_t2p_l12028_c9f6bb5098_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l12028_c9f6bb5098_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l12029_831ae2ffd9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l12029_831ae2ffd9_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l12029_831ae2ffd9_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 4
                if value_10:
                    try:
                        value_11 = local_t2p_l12029_831ae2ffd9_6
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = _Cell("t2p: indirect eval needs a global script environment")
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

_linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054 = False
def fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054"
    global _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054, unit_232313f05355
    if not _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("eval")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.value = _storage._store_722c8d56560652(state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.get()
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31 = False
def fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31(state, local_t2p_l12030_5bde7c95ff_0, local_t2p_l12031_4c78c86ae7_1, local_t2p_l12032_9784542c36_2, local_t2p_l12033_54147b1452_3):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31"
    global _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31 = True
    with state._heap.frame(state, (local_t2p_l12030_5bde7c95ff_0, local_t2p_l12031_4c78c86ae7_1, local_t2p_l12032_9784542c36_2, local_t2p_l12033_54147b1452_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l12034_50ad8cd84c_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l12034_50ad8cd84c_5)
                    value_8 = value_7
                local_t2p_l12035_bbbdfba3cc_8 = value_8
                _roots.scopes[-1].append(local_t2p_l12035_bbbdfba3cc_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        with _roots.heap.scope_context:
                            try:
                                value_10 = local_t2p_l12030_5bde7c95ff_0.get()
                                value_11 = value_10.encode('utf-16-le')
                                def value_12(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_13 = value_12(value_11)
                                local_t2p_l12036_8744ae0d6c_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l12036_8744ae0d6c_13)
                            value_16 = value_15
                        value_17 = _roots.keep(Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_16, 0.0))
                        local_t2p_l12037_b67c5cd605_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l12037_b67c5cd605_17)
                    value_20 = value_19
                local_t2p_l12038_d57f8043ae_20 = value_20
                _roots.scopes[-1].append(local_t2p_l12038_d57f8043ae_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_22 = local_t2p_l12038_d57f8043ae_20
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                        value_25 = local_t2p_l12038_d57f8043ae_20
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = len(value_28.cells)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = value_24 < value_31
                        value_33 = value_32
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_33:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l12038_d57f8043ae_20
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_35)
                            local_t2p_l12039_4eeac89c65_36 = value_36
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l12039_4eeac89c65_36
                            value_39 = value_38 == ""
                            value_40 = value_39
                            if not value_39:
                                value_41 = local_t2p_l12039_4eeac89c65_36
                                value_42 = value_41 == "arguments"
                                value_40 = value_42
                            value_43 = value_40
                            if not value_40:
                                value_44 = local_t2p_l12039_4eeac89c65_36
                                value_45 = value_44 == "eval"
                                value_43 = value_45
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_46)
                                    state._heap.poll()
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
                            value_47 = local_t2p_l12035_bbbdfba3cc_8
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l12039_4eeac89c65_36
                            value_50 = value_48.capacity
                            try:
                                value_48.cells.append(_Cell(value_49))
                                value_51 = len(value_48.cells)
                                value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                if value_48.capacity != value_50:
                                    value_48.owner = object()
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
                            value_52 = local_t2p_l12038_d57f8043ae_20
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(44.0)
                            _stmt_stack[-1].append(value_54)
                            value_55 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_53, value_54)
                            value_56 = not (value_55)
                            if value_56:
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
                value_57 = local_t2p_l12038_d57f8043ae_20
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                value_60 = local_t2p_l12038_d57f8043ae_20
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_59 != value_66
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_68)
                        state._heap.poll()
                        _roots.operands[0].append(value_68)
                        return value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_69 = local_t2p_l12031_4c78c86ae7_1.get()
                                value_70 = value_69.encode('utf-16-le')
                                def value_71(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_72 = value_71(value_70)
                                local_t2p_l12040_801b6ae84e_72 = _roots.bind(_Cell(value_72))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_74 = _roots.keep(local_t2p_l12040_801b6ae84e_72)
                            value_75 = value_74
                        value_76 = _roots.keep(Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_75, 0.0))
                        local_t2p_l12041_d17cd4e0b4_76 = _roots.bind(_Cell(value_76))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l12041_d17cd4e0b4_76)
                    value_79 = value_78
                local_t2p_l12042_699ef0a408_79 = value_79
                _roots.scopes[-1].append(local_t2p_l12042_699ef0a408_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l12042_699ef0a408_79
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_82)
                local_t2p_l12043_1d260f60e4_83 = value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = -(1.0)
                local_t2p_l12044_a2abfdc16b_85 = _roots.bind(_Cell(value_85))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l12043_1d260f60e4_83
                value_88 = value_87 == "with"
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l12042_699ef0a408_79
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(40.0)
                        _stmt_stack[-1].append(value_91)
                        value_92 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_90, value_91)
                        value_93 = not (value_92)
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_94)
                                state._heap.poll()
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
                        value_95 = local_t2p_l12035_bbbdfba3cc_8
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l12042_699ef0a408_79
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_98)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_96, value_100)
                        local_t2p_l12044_a2abfdc16b_85.value = value_101
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l12044_a2abfdc16b_85.get()
                        value_103 = value_102 < 0.0
                        value_104 = value_103
                        if not value_103:
                            value_105 = local_t2p_l12042_699ef0a408_79
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(41.0)
                            _stmt_stack[-1].append(value_107)
                            value_108 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_106, value_107)
                            value_109 = not (value_108)
                            value_104 = value_109
                        value_110 = value_104
                        if not value_104:
                            value_111 = local_t2p_l12042_699ef0a408_79
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(123.0)
                            _stmt_stack[-1].append(value_113)
                            value_114 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_112, value_113)
                            value_115 = not (value_114)
                            value_110 = value_115
                        if value_110:
                            _stmt_stack.append([])
                            try:
                                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_116)
                                state._heap.poll()
                                _roots.operands[0].append(value_116)
                                return value_116
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_117 = local_t2p_l12042_699ef0a408_79
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_118)
                        local_t2p_l12043_1d260f60e4_83 = value_119
                    except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l12043_1d260f60e4_83
                value_121 = value_120 != "return"
                value_122 = value_121
                if not value_121:
                    value_123 = local_t2p_l12042_699ef0a408_79
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_124)
                    value_122 = value_125
                value_126 = value_122
                if not value_122:
                    value_127 = local_t2p_l12042_699ef0a408_79
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_128)
                    value_130 = value_129 != "eval"
                    value_126 = value_130
                value_131 = value_126
                if not value_126:
                    value_132 = local_t2p_l12042_699ef0a408_79
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = _Cell(40.0)
                    _stmt_stack[-1].append(value_134)
                    value_135 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_133, value_134)
                    value_136 = not (value_135)
                    value_131 = value_136
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_137)
                        state._heap.poll()
                        _roots.operands[0].append(value_137)
                        return value_137
                    except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l12042_699ef0a408_79
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_139)
                local_t2p_l12045_5d6d7d4b90_140 = value_140
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l12035_bbbdfba3cc_8
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l12045_5d6d7d4b90_140
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_143, value_145)
                value_147 = value_146 < 0.0
                value_148 = value_147
                if not value_147:
                    value_149 = local_t2p_l12042_699ef0a408_79
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = _Cell(41.0)
                    _stmt_stack[-1].append(value_151)
                    value_152 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_150, value_151)
                    value_153 = not (value_152)
                    value_148 = value_153
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_154)
                        state._heap.poll()
                        _roots.operands[0].append(value_154)
                        return value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                value_155 = local_t2p_l12042_699ef0a408_79
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(59.0)
                _stmt_stack[-1].append(value_157)
                value_158 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_156, value_157)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l12044_a2abfdc16b_85.get()
                value_160 = value_159 >= 0.0
                value_161 = value_160
                if value_160:
                    value_162 = local_t2p_l12042_699ef0a408_79
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(125.0)
                    _stmt_stack[-1].append(value_164)
                    value_165 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_163, value_164)
                    value_166 = not (value_165)
                    value_161 = value_166
                if value_161:
                    _stmt_stack.append([])
                    try:
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_167)
                        state._heap.poll()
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
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l12042_699ef0a408_79
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l12042_699ef0a408_79
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                _stmt_stack[-1].append(value_172)
                value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                value_174 = local_t2p_l12042_699ef0a408_79
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174.get()
                _stmt_stack[-1].append(value_175)
                value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                _stmt_stack[-1].append(value_176)
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _stmt_stack[-1].append(value_177)
                value_178 = len(value_177.cells)
                value_179 = int(value_178) & ((1 << 64) - 1)
                value_180 = float(value_179)
                value_181 = value_173 != value_180
                if value_181:
                    _stmt_stack.append([])
                    try:
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_182)
                        state._heap.poll()
                        _roots.operands[0].append(value_182)
                        return value_182
                    except (_Return, _Thrown) as _stmt_error:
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
                value_183 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state)
                _stmt_stack[-1].append(value_183)
                local_t2p_l12046_4626c331cb_183 = value_183
                _roots.scopes[-1].append(local_t2p_l12046_4626c331cb_183)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = _Cell("")
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l12032_9784542c36_2.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l12033_54147b1452_3.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l12035_bbbdfba3cc_8
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _roots.keep(local_t2p_l12044_a2abfdc16b_85)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = local_t2p_l12045_5d6d7d4b90_140
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = local_t2p_l12046_4626c331cb_183
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                def value_198(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7):
                        return fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_199 = capture0.get()
                        value_200 = value_199.clone() if value_199 is not None else None
                        value_201 = _Cell(value_200)
                        value_202 = capture1.get()
                        value_203 = value_202.clone() if value_202 is not None else None
                        value_204 = _Cell(value_203)
                        value_205 = capture2.get()
                        value_206 = _Cell(value_205)
                        value_207 = capture3.get()
                        value_208 = _Cell(value_207)
                        value_209 = capture4.get()
                        value_210 = _Cell(value_209)
                        value_211 = capture5.get()
                        value_212 = _Cell(value_211)
                        return value_198(value_201, value_204, value_206, value_208, value_210, value_212)
                    return _Function(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_213 = _roots.keep(value_198(value_187, value_189, value_191, value_193, value_195, value_197))
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_185, value_214)
                _stmt_stack[-1].append(value_215)
                _roots.operands[0].append(value_215)
                return value_215
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31 = False
def fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31(state, local_t2p_l12047_cced10e564_0, local_t2p_l12048_843e991ac1_1, local_t2p_l12049_4b83d7b952_2, local_t2p_l12050_3090db4f92_3, local_t2p_l12051_c955d3da56_4, local_t2p_l12052_57ddcf2d6e_5, local_t2p_l12053_e71c763411_6):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31"
    global _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31 = True
    with state._heap.frame(state, (local_t2p_l12047_cced10e564_0, local_t2p_l12048_843e991ac1_1, local_t2p_l12049_4b83d7b952_2, local_t2p_l12050_3090db4f92_3, local_t2p_l12051_c955d3da56_4, local_t2p_l12052_57ddcf2d6e_5, local_t2p_l12053_e71c763411_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                local_t2p_l12054_b54704374f_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12050_3090db4f92_3.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = value_11 >= 0.0
                if value_12:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l12053_e71c763411_6.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l12050_3090db4f92_3.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_17)
                            _stmt_stack[-1].append(value_18)
                            local_t2p_l12055_5201d7ef01_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l12055_5201d7ef01_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l12055_5201d7ef01_18
                            value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                            value_22 = value_21 == 1
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l12055_5201d7ef01_18
                                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                                value_26 = value_25 == 0
                                value_23 = value_26
                            if value_23:
                                _stmt_stack.append([])
                                try:
                                    value_27 = _Cell("Cannot convert undefined or null to object")
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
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
                            value_29 = local_t2p_l12055_5201d7ef01_18
                            value_30 = _storage._copy_722c8d56560652(value_29, False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_32)
                            state._heap.poll()
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, value_31, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l12054_b54704374f_8.value = _storage._store_722c8d56560652(local_t2p_l12054_b54704374f_8.value, value_34)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l12052_57ddcf2d6e_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._read_tag_722c8d56560652(value_35, _roots.operands[-1])
                value_37 = value_36 == 0
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l12052_57ddcf2d6e_5.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                    value_41 = value_40 == 1
                    value_38 = value_41
                if value_38:
                    value_43 = local_t2p_l12048_843e991ac1_1.get()
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.invoke()
                    _stmt_stack[-1].append(value_44)
                    value_42 = value_44
                else:
                    value_45 = local_t2p_l12052_57ddcf2d6e_5.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_48)
                    state._heap.poll()
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, value_47, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_42 = value_50
                local_t2p_l12056_ed41ff20ae_50 = value_42
                _roots.scopes[-1].append(local_t2p_l12056_ed41ff20ae_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_52 = local_t2p_l12049_4b83d7b952_2.get()
                        value_53 = local_t2p_l12053_e71c763411_6.get()
                        value_54 = local_t2p_l12054_b54704374f_8.get()
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        value_56 = local_t2p_l12056_ed41ff20ae_50
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        value_58 = local_t2p_l12047_cced10e564_0.get()
                        value_59 = Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(value_52, value_53, value_55, value_57, value_58)
                        local_t2p_l12057_17dacbb60e_59 = _roots.bind(_Cell(value_59))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l12057_17dacbb60e_59)
                    value_62 = value_61
                local_t2p_l12058_96b61e2571_62 = value_62
                _roots.scopes[-1].append(local_t2p_l12058_96b61e2571_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l12058_96b61e2571_62
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("eval")
                _stmt_stack[-1].append(value_66)
                value_67 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l12059_0e251a421b_67 = value_67
                _roots.scopes[-1].append(local_t2p_l12059_0e251a421b_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l12058_96b61e2571_62
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12051_c955d3da56_4.get()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_70, value_72)
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_722c8d56560652(value_75, False)
                _stmt_stack[-1].append(value_76)
                local_t2p_l12060_c456310f2c_76 = value_76
                _roots.scopes[-1].append(local_t2p_l12060_c456310f2c_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l12059_0e251a421b_67
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                _stmt_stack[-1].append(value_80)
                value_81 = _storage._copy_722c8d56560652(value_80, False)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_82, value_84)
                value_86 = not (value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l12059_0e251a421b_67
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                        _stmt_stack[-1].append(value_89)
                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l12059_0e251a421b_67
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                        _stmt_stack[-1].append(value_94)
                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        with _roots.heap.scope_context:
                            try:
                                value_97 = local_t2p_l12060_c456310f2c_76
                                value_98 = _storage._copy_722c8d56560652(value_97, False)
                                value_99 = _Cell(value_98)
                                value_100 = _Vector([value_99], 1)
                                local_t2p_l12061_fe590eebe9_100 = _roots.bind(_Cell(value_100))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = _roots.keep(local_t2p_l12061_fe590eebe9_100)
                            value_103 = value_102
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_91, value_96, value_104)
                        _stmt_stack[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l12058_96b61e2571_62
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l12060_c456310f2c_76
                value_109 = _storage._copy_722c8d56560652(value_108, False)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d(state, value_107, value_110)
                _stmt_stack[-1].append(value_111)
                _roots.operands[0].append(value_111)
                return value_111
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac(state, local_t2p_l12062_4732a7b3ff_0, local_t2p_l12063_d18b665a0a_1, local_t2p_l12064_58793878c5_2, local_t2p_l12065_8216728361_3, local_t2p_l12066_a8269a01b2_4, local_t2p_l12067_c4cfd50233_5, local_t2p_l12068_967f04668c_6, local_t2p_l12069_753ca3d9f2_7):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac"
    with state._heap.frame(state, (local_t2p_l12062_4732a7b3ff_0, local_t2p_l12063_d18b665a0a_1, local_t2p_l12064_58793878c5_2, local_t2p_l12065_8216728361_3, local_t2p_l12066_a8269a01b2_4, local_t2p_l12067_c4cfd50233_5, local_t2p_l12068_967f04668c_6, local_t2p_l12069_753ca3d9f2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l12067_c4cfd50233_5.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12062_4732a7b3ff_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12063_d18b665a0a_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12064_58793878c5_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12065_8216728361_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12066_a8269a01b2_4.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12068_967f04668c_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l12069_753ca3d9f2_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_28 = capture0.get()
                        value_29 = value_28.clone() if value_28 is not None else None
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = value_31.clone() if value_31 is not None else None
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture6.get()
                        value_44 = _Cell(value_43)
                        return value_27(value_30, value_33, value_35, value_37, value_39, value_42, value_44)
                    return _Function(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_45 = _roots.keep(value_27(value_13, value_15, value_17, value_19, value_21, value_24, value_26))
                if value_11 is None:
                    raise PortableFault(1, None)
                value_46 = value_11.invoke(value_45)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb = False
def fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb"
    global _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb = True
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

def fn_t2p_rt_dynamic_scope_ts_t2p_u7432705f727_a935c3de15(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_t2p_u7432705f727_a935c3de15"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb(state)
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
