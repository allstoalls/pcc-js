# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s4669656c645f343539"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

class Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s4669656c64735f353238"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(0)

class Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_RecordFields):
    "Source record: t2p_u7432705f72745f707269766174655f6669656c64735f7473_s436c6173734669656c644b65795f33333633"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_slot_6558838331(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

def fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2) -> float:
    "Generated function: fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa"
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5_b0cb50bf84_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l5_b0cb50bf84_3
                            value_6 = local_t2p_l2_2f5406a576_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l2_2f5406a576_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l5_b0cb50bf84_3
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l6_67104717c4_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l6_67104717c4_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l6_67104717c4_22
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l3_4724bf89c3_1.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _reference_identity(value_26) == _reference_identity(value_27)
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l6_67104717c4_22
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        value_33 = local_t2p_l4_683efe3e44_2.get()
                                        value_34 = value_32 == value_33
                                        value_29 = value_34
                                    if value_29:
                                        def value_35():
                                            nonlocal local_t2p_l5_b0cb50bf84_3
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l5_b0cb50bf84_3
                                                return (value_36,)
                                        _forwarded = value_35()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l5_b0cb50bf84_3
                                value_38 = value_37 + 1.0
                                local_t2p_l5_b0cb50bf84_3 = value_38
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
                value_39 = -(1.0)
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

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966 = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966"
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldA_3dc5db1966 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: private field initialization requires an object")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                value_10 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                _stmt_stack[-1].append(value_12)
                value_13 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.get()
                _stmt_stack[-1].append(value_13)
                if not isinstance(value_10, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_10.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
                value_14 = _roots.keep(value_10.entries.get(id(value_12)))
                if value_14 is None:
                    value_15 = value_13
                else:
                    value_15 = value_14[1]
                value_16 = _roots.keep(value_15)
                local_t2p_l11_3de17e38ad_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l11_3de17e38ad_16.get()
                _stmt_stack[-1].append(value_18)
                value_19 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _reference_identity(value_18) == _reference_identity(value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = _Vector([], 0)
                                        local_t2p_l12_ce5cecb714_21 = _roots.bind(_Cell(value_21))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_23 = _roots.keep(local_t2p_l12_ce5cecb714_21)
                                    value_24 = value_23
                                value_25 = _roots.keep(Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(value_24))
                                local_t2p_l13_7c5e0b83ce_25 = _roots.bind(_Cell(value_25))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l13_7c5e0b83ce_25)
                            value_28 = value_27
                        local_t2p_l11_3de17e38ad_16.value = value_28
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30.tag != 7:
                            raise PortableFault(1, None)
                        value_31 = value_30._read(0)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l11_3de17e38ad_16.get()
                        _stmt_stack[-1].append(value_32)
                        if not isinstance(value_29, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_29.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                        value_29.set_entry(value_31, value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l11_3de17e38ad_16.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9_48b1474cb7_2.get()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_34, value_36, value_38)
                value_40 = value_39 >= 0.0
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l9_48b1474cb7_2.get()
                        value_42 = "Cannot initialize " + value_41
                        value_43 = value_42 + " twice on the same object"
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_44)
                        _stmt_stack[-1].append(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l11_3de17e38ad_16.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        value_50 = local_t2p_l8_73d7c64049_1.get()
                        value_51 = local_t2p_l9_48b1474cb7_2.get()
                        value_52 = local_t2p_l10_bfb1783f2d_3.get()
                        value_53 = Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(value_50, value_51, value_52)
                        local_t2p_l14_1e0578a88a_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l14_1e0578a88a_53)
                    value_56 = value_55
                value_57 = value_49.capacity
                try:
                    value_49.cells.append(_Cell(value_56))
                    value_58 = len(value_49.cells)
                    value_49.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                    if value_49.capacity != value_57:
                        value_49.owner = object()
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

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2) -> bool:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a"
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldH_b73210536a = True
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l15_c11a0aeb31_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l17_abcbcd630c_2.get()
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        state._heap.poll()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_8, value_12)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.get()
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.get()
                _stmt_stack[-1].append(value_17)
                if not isinstance(value_14, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                value_18 = _roots.keep(value_14.entries.get(id(value_16)))
                if value_18 is None:
                    value_19 = value_17
                else:
                    value_19 = value_18[1]
                value_20 = _roots.keep(value_19)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l16_0ee134e0ea_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l17_abcbcd630c_2.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_21, value_23, value_25)
                value_27 = value_26 >= 0.0
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2):
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c"
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c = True
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = local_t2p_l18_8601e4b9fd_0.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8.tag != 7:
                                raise PortableFault(1, None)
                            value_9 = value_8._read(0)
                            _stmt_stack[-1].append(value_9)
                            value_10 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.get()
                            _stmt_stack[-1].append(value_10)
                            if not isinstance(value_7, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                            value_11 = _roots.keep(value_7.entries.get(id(value_9)))
                            if value_11 is None:
                                value_12 = value_10
                            else:
                                value_12 = value_11[1]
                            value_13 = _roots.keep(value_12)
                            local_t2p_l21_5df930dc86_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l21_5df930dc86_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l21_5df930dc86_13
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l19_4c1a73dcb3_1.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l20_414de710bd_2.get()
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_16, value_18, value_20)
                            local_t2p_l22_ac72df1520_21 = value_21
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l22_ac72df1520_21
                            value_24 = value_23 >= 0.0
                            if value_24:
                                try:
                                    value_25 = local_t2p_l21_5df930dc86_13
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = local_t2p_l22_ac72df1520_21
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
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                    _roots.operands[0].append(value_34)
                                    return value_34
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
                value_35 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = value_35.tag
                value_37 = value_36 == 1
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l18_8601e4b9fd_0.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39.tag
                    value_41 = value_40 == 0
                    value_38 = value_41
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l18_8601e4b9fd_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_43)
                        value_45 = "Cannot read properties of " + value_44
                        value_46 = value_45 + " (reading '"
                        value_47 = local_t2p_l20_414de710bd_2.get()
                        value_48 = value_46 + value_47
                        value_49 = value_48 + "')"
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l20_414de710bd_2.get()
                value_53 = "Cannot read private member " + value_52
                value_54 = value_53 + " from an object whose class did not declare it"
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_55)
                _stmt_stack[-1].append(value_56)
                _roots.operands[0].append(value_56)
                return value_56
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59 = False
def fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59"
    global _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_8 = state.global_t2p_rt_private_fields_ts_receivers_911___00480a5707.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l23_70c7383ef8_0.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = state.global_t2p_rt_private_fields_ts_missing_976____6a1f9d88e3.get()
                            _stmt_stack[-1].append(value_11)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                            value_12 = _roots.keep(value_8.entries.get(id(value_10)))
                            if value_12 is None:
                                value_13 = value_11
                            else:
                                value_13 = value_12[1]
                            value_14 = _roots.keep(value_13)
                            local_t2p_l27_bbe1d21ecf_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l27_bbe1d21ecf_14
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l24_80c640f929_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l25_e68f9c066f_2.get()
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = fn_t2p_rt_private_fields_ts_indexOfField_10_1da46475fa(state, value_17, value_19, value_21)
                            local_t2p_l28_fa5f01525c_22 = value_22
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l28_fa5f01525c_22
                            value_25 = value_24 >= 0.0
                            if value_25:
                                try:
                                    value_26 = None
                                    try:
                                        value_28 = local_t2p_l27_bbe1d21ecf_14
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l28_fa5f01525c_22
                                        value_33 = value_32
                                        if math.isnan(value_33):
                                            value_33 = 0
                                        elif math.isinf(value_33):
                                            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                        else:
                                            value_33 = int(value_33)
                                        value_34 = int(value_33) & ((1 << 64) - 1)
                                        if value_34 < 0 or value_34 >= len(value_31.cells):
                                            raise PortableFault(1, None)
                                        value_35 = value_31.cells[value_34].get()
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_27 = value_36
                                    except PortableFault as value_37:
                                        value_26 = value_37
                                        value_27 = None
                                    value_38 = local_t2p_l26_3953cfda15_3.get()
                                    if value_26 is not None:
                                        raise value_26
                                    value_27._cell(2).value = value_38
                                finally:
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
                value_39 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = value_39.tag
                value_41 = value_40 == 1
                value_42 = value_41
                if not value_41:
                    value_43 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43.tag
                    value_45 = value_44 == 0
                    value_42 = value_45
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l23_70c7383ef8_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_47)
                        value_49 = "Cannot set properties of " + value_48
                        value_50 = value_49 + " (setting '"
                        value_51 = local_t2p_l25_e68f9c066f_2.get()
                        value_52 = value_50 + value_51
                        value_53 = value_52 + "')"
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_54)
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
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l25_e68f9c066f_2.get()
                value_57 = "Cannot write private member " + value_56
                value_58 = value_57 + " to an object whose class did not declare it"
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_59)
                _stmt_stack[-1].append(value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff = False
def fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff"
    global _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_private_fields_ts_jsStoreClassCom_9ba50520ff = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: computed class field key needs its class object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                        _stmt_stack[-1].append(value_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l32_adacdc6612_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l32_adacdc6612_9)
                    value_12 = value_11
                local_t2p_l33_2273933e52_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.get()
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                if not isinstance(value_14, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                value_17 = id(value_16) in value_14.entries
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l33_2273933e52_12.get()
                        _stmt_stack[-1].append(value_21)
                        if not isinstance(value_18, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                        value_22 = _roots.keep(value_18.entries.get(id(value_20)))
                        if value_22 is None:
                            value_23 = value_21
                        else:
                            value_23 = value_22[1]
                        value_24 = _roots.keep(value_23)
                        local_t2p_l33_2273933e52_12.value = value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 7:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l33_2273933e52_12.get()
                        _stmt_stack[-1].append(value_28)
                        if not isinstance(value_25, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
                        value_25.set_entry(value_27, value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l34_ff37ecc8ca_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l34_ff37ecc8ca_28
                            value_31 = local_t2p_l33_2273933e52_12.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_30 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l33_2273933e52_12.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l34_ff37ecc8ca_28
                                value_41 = value_40
                                if math.isnan(value_41):
                                    value_41 = 0
                                elif math.isinf(value_41):
                                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                else:
                                    value_41 = int(value_41)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                if value_42 < 0 or value_42 >= len(value_39.cells):
                                    raise PortableFault(1, None)
                                value_43 = value_39.cells[value_42].get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                value_46 = local_t2p_l30_f4b3324412_1.get()
                                value_47 = value_45 == value_46
                                if value_47:
                                    try:
                                        value_48 = None
                                        try:
                                            value_50 = local_t2p_l33_2273933e52_12.get()
                                            if value_50 is None:
                                                raise PortableFault(1, None)
                                            value_51 = value_50.get()
                                            value_52 = local_t2p_l34_ff37ecc8ca_28
                                            value_53 = value_52
                                            if math.isnan(value_53):
                                                value_53 = 0
                                            elif math.isinf(value_53):
                                                value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                            else:
                                                value_53 = int(value_53)
                                            value_54 = int(value_53) & ((1 << 64) - 1)
                                            if value_54 < 0 or value_54 >= len(value_51.cells):
                                                raise PortableFault(1, None)
                                            value_55 = value_51.cells[value_54].get()
                                            if value_55 is None:
                                                raise PortableFault(1, None)
                                            value_56 = value_55.get()
                                            value_49 = value_56
                                        except PortableFault as value_57:
                                            value_48 = value_57
                                            value_49 = None
                                        value_58 = local_t2p_l31_c45a39a612_2.get()
                                        if value_48 is not None:
                                            raise value_48
                                        value_49._cell(1).value = value_58
                                    finally:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_59 = local_t2p_l34_ff37ecc8ca_28
                                value_60 = value_59 + 1.0
                                local_t2p_l34_ff37ecc8ca_28 = value_60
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
                value_61 = local_t2p_l33_2273933e52_12.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                with _roots.heap.scope_context:
                    try:
                        value_63 = local_t2p_l30_f4b3324412_1.get()
                        value_64 = local_t2p_l31_c45a39a612_2.get()
                        value_65 = Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(value_63, value_64)
                        local_t2p_l35_b2aa569bbd_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l35_b2aa569bbd_65)
                    value_68 = value_67
                value_69 = value_62.capacity
                try:
                    value_62.cells.append(_Cell(value_68))
                    value_70 = len(value_62.cells)
                    value_62.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                    if value_62.capacity != value_69:
                        value_62.owner = object()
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

_linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7 = False
def fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1):
    "Generated function: fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7"
    global _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l36_817f2a98e4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l38_1ba6fabe56_5 = value_5
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l38_1ba6fabe56_5
                value_8 = value_7.tag
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: computed class field key needs its class object")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = _Vector([], 0)
                        local_t2p_l39_f5e4bdac94_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l39_f5e4bdac94_12)
                    value_15 = value_14
                local_t2p_l40_8779ef86a9_15 = value_15
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_t2p_rt_private_fields_ts_classFieldKeys__c7cf157246.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l38_1ba6fabe56_5
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l40_8779ef86a9_15
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_21 = _roots.keep(value_17.entries.get(id(value_19)))
                if value_21 is None:
                    value_22 = value_20
                else:
                    value_22 = value_21[1]
                value_23 = _roots.keep(value_22)
                local_t2p_l41_2e65edf862_23 = value_23
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l42_cf6373f4d7_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l42_cf6373f4d7_24
                            value_27 = local_t2p_l41_2e65edf862_23
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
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
                                value_34 = local_t2p_l41_2e65edf862_23
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l42_cf6373f4d7_24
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
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                value_42 = local_t2p_l37_91a9f6584d_1.get()
                                value_43 = value_41 == value_42
                                if value_43:
                                    try:
                                        value_44 = local_t2p_l41_2e65edf862_23
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_46 = local_t2p_l42_cf6373f4d7_24
                                        value_47 = value_46
                                        if math.isnan(value_47):
                                            value_47 = 0
                                        elif math.isinf(value_47):
                                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                        else:
                                            value_47 = int(value_47)
                                        value_48 = int(value_47) & ((1 << 64) - 1)
                                        if value_48 < 0 or value_48 >= len(value_45.cells):
                                            raise PortableFault(1, None)
                                        value_49 = value_45.cells[value_48].get()
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                        _roots.operands[0].append(value_51)
                                        return value_51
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
                                value_52 = local_t2p_l42_cf6373f4d7_24
                                value_53 = value_52 + 1.0
                                local_t2p_l42_cf6373f4d7_24 = value_53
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
                value_54 = _Cell("t2p: computed class field key needs its class definition")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_54)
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

_linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a = False
def fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a"
    global _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a, unit_de618a50001c
    if not _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_92929e234a = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l45_43479e4ff3_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l44_98e87f3811_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l46_1d7e83e9bb_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_6, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745 = False
def fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3) -> None:
    "Generated function: fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745"
    global _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_private_fields_ts_jsDefineClassCo_da79844745 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l48_6e13c3f6c3_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_private_fields_ts_computedFieldKe_1feba5e0d7(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l51_495981ac44_9 = value_9
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l50_a93244f920_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 != 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: missing computed class field arrow")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
                        _stmt_stack[-1].append(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l50_a93244f920_3.get()
                _stmt_stack[-1].append(value_16)
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l51_495981ac44_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNameComputedCallable_12_a0c1a8d287(state, value_18, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l49_dfa465f779_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l51_495981ac44_9
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l50_a93244f920_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_24, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858(state):
    "Generated function: fn_t2p_rt_private_fields_ts_receivers_911___4ac2d11858"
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

def fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54(state):
    "Generated function: fn_t2p_rt_private_fields_ts_missing_976___i_feb8634a54"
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
                        value_5 = _roots.keep(Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(value_4))
                        local_t2p_l1_135d58562b_5 = _roots.bind(_Cell(value_5))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1_135d58562b_5)
                    value_8 = value_7
                _roots.operands[0].append(value_8)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23(state):
    "Generated function: fn_t2p_rt_private_fields_ts_classFieldKeys__abd93fbe23"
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
