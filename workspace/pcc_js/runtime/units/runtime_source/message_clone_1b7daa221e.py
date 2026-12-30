# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_message_clone_ts_JsMessageNode_10_5884f4806d(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d6573736167654e6f64655f31303330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(1)

    @property
    def _slot_packed_88cb8a087b(self):
        return self._cell(2)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(3)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(4)

class Type_t2p_rt_message_clone_ts_JsMessageSnapsho_f73f947c36(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d657373616765536e617073686f745f31313539"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_root_4813494d13(self):
        return self._cell(0)

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(1)

class Type_t2p_rt_message_clone_ts_JsMessageWriteRe_5b0637f605(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d6573736167655772697465526573756c745f31343832"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ok_2689367b20(self):
        return self._cell(0)

    @property
    def _slot_snapshot_16a0eeb079(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

class Type_t2p_rt_message_clone_ts_Writer_1577____b5e450982c(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s5772697465725f31353737"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_memory_c064fbca9d(self):
        return self._cell(0)

    @property
    def _slot_sourceRoots_8446753511(self):
        return self._cell(1)

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(2)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(3)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(4)

class Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6d6573736167655f636c6f6e655f7473_s4a734d65737361676556616c75655f363436"
    __slots__ = ()
Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(0, ())
Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_1 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(1, ())

def fn_t2p_rt_message_clone_ts_reject_2002____2e27773213(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_message_clone_ts_reject_2002____2e27773213"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l0_f2d30b3280_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                if value_3 is not None:
                    raise value_3
                value_4._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l0_f2d30b3280_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l1_135d58562b_1.get()
                value_14 = value_13 + " could not be cloned."
                if value_8 is not None:
                    raise value_8
                value_9._cell(4).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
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

def fn_t2p_rt_message_clone_ts_hasLocal_2173____b8defe9082(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_hasLocal_2173____b8defe9082"
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4_683efe3e44_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4_683efe3e44_2
                            value_5 = local_t2p_l2_2f5406a576_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l2_2f5406a576_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l4_683efe3e44_2
                                    value_19 = value_18
                                    if math.isnan(value_19):
                                        value_19 = 0
                                    elif math.isinf(value_19):
                                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                    else:
                                        value_19 = int(value_19)
                                    value_20 = int(value_19) & ((1 << 64) - 1)
                                    if value_20 < 0 or value_20 >= len(value_17.cells):
                                        raise PortableFault(1, None)
                                    value_21 = value_17.cells[value_20].get()
                                    local_t2p_l5_b0cb50bf84_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l5_b0cb50bf84_21
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = value_25.tag
                                    value_27 = value_26 == 4
                                    value_28 = value_27
                                    if value_27:
                                        value_29 = local_t2p_l5_b0cb50bf84_21
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 4:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        value_33 = local_t2p_l3_4724bf89c3_1.get()
                                        value_34 = value_32 == value_33
                                        value_28 = value_34
                                    if value_28:
                                        def value_35():
                                            nonlocal local_t2p_l4_683efe3e44_2
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_35()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l4_683efe3e44_2
                                value_37 = value_36 + 1.0
                                local_t2p_l4_683efe3e44_2 = value_37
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
                return False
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

_linked_fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294 = False
def fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294"
    global _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9_48b1474cb7_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l9_48b1474cb7_3
                            value_6 = local_t2p_l6_67104717c4_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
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
                                    value_15 = local_t2p_l6_67104717c4_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l9_48b1474cb7_3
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
                                    local_t2p_l10_bfb1783f2d_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l10_bfb1783f2d_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = value_26.tag
                                    value_28 = value_27 == 4
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l10_bfb1783f2d_22.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                        _stmt_stack[-1].append(value_32)
                                        if value_32.tag != 4:
                                            raise PortableFault(1, None)
                                        value_33 = value_32._read(0)
                                        value_34 = local_t2p_l7_cf2c831fd4_1.get()
                                        value_35 = value_33 == value_34
                                        value_29 = value_35
                                    if value_29:
                                        def value_36():
                                            nonlocal local_t2p_l9_48b1474cb7_3
                                            with _roots.heap.statement_context:
                                                value_37 = local_t2p_l10_bfb1783f2d_22.get()
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                                value_40 = not (value_39)
                                                value_41 = value_40
                                                if value_40:
                                                    value_42 = local_t2p_l10_bfb1783f2d_22.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                                    value_45 = value_44 == ""
                                                    value_41 = value_45
                                                value_46 = value_41
                                                if value_41:
                                                    value_47 = local_t2p_l10_bfb1783f2d_22.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l8_73d7c64049_2.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_50, value_52)
                                                    value_46 = value_53
                                                raise _Return(value_46)
                                        value_36()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_54 = local_t2p_l9_48b1474cb7_3
                                value_55 = value_54 + 1.0
                                local_t2p_l9_48b1474cb7_3 = value_55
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
                return False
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

_linked_fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02 = False
def fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02"
    global _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l16_0ee134e0ea_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l13_7c5e0b83ce_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l12_ce5cecb714_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l13_7c5e0b83ce_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_13, value_15)
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l13_7c5e0b83ce_2.get()
                            _stmt_stack[-1].append(value_18)
                            if value_18.tag != 7:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_22, value_26)
                            value_17 = value_27
                        value_28 = value_17
                        if value_17:
                            value_29 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = value_31.tag
                            value_33 = value_32 == 1
                            value_28 = value_33
                        value_34 = value_28
                        if value_28:
                            value_35 = local_t2p_l12_ce5cecb714_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("constructor")
                            _stmt_stack[-1].append(value_37)
                            value_38 = fn_t2p_rt_message_clone_ts_hasLocal_2173____b8defe9082(state, value_36, value_37)
                            value_39 = not (value_38)
                            value_34 = value_39
                        value_40 = value_34
                        if value_34:
                            value_41 = local_t2p_l12_ce5cecb714_1.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("toString")
                            _stmt_stack[-1].append(value_43)
                            value_44 = fn_t2p_rt_message_clone_ts_hasLocal_2173____b8defe9082(state, value_42, value_43)
                            value_45 = not (value_44)
                            value_40 = value_45
                        value_46 = value_40
                        if value_40:
                            value_47 = local_t2p_l13_7c5e0b83ce_2.get()
                            _stmt_stack[-1].append(value_47)
                            if value_47.tag != 7:
                                raise PortableFault(1, None)
                            value_48 = value_47._read(0)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("toString")
                            _stmt_stack[-1].append(value_50)
                            value_51 = fn_t2p_rt_message_clone_ts_hasLocal_2173____b8defe9082(state, value_49, value_50)
                            value_52 = not (value_51)
                            value_46 = value_52
                        value_53 = value_46
                        if value_46:
                            value_54 = local_t2p_l13_7c5e0b83ce_2.get()
                            _stmt_stack[-1].append(value_54)
                            if value_54.tag != 7:
                                raise PortableFault(1, None)
                            value_55 = value_54._read(0)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("constructor")
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l14_1e0578a88a_3.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294(state, value_56, value_57, value_59)
                            value_53 = value_60
                        value_61 = value_53
                        if value_53:
                            value_62 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("toString")
                            _stmt_stack[-1].append(value_64)
                            value_65 = state.global_t2p_rt_message_clone_ts_baseToString_916_a6c56ff90c.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = fn_t2p_rt_message_clone_ts_unchangedData_24_8347742294(state, value_63, value_64, value_66)
                            value_61 = value_67
                        local_t2p_l16_0ee134e0ea_5 = value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l16_0ee134e0ea_5
                value_69 = not (value_68)
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = _Cell("t2p: message clone diagnostics need the original native prototype profile")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_70)
                        _stmt_stack[-1].append(value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_72)
                        return value_72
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
                value_73 = local_t2p_l11_3de17e38ad_0.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l15_c11a0aeb31_4.get()
                value_76 = "#<" + value_75
                value_77 = value_76 + ">"
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = fn_t2p_rt_message_clone_ts_reject_2002____2e27773213(state, value_74, value_78)
                _stmt_stack[-1].append(value_79)
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2 = False
def fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2"
    global _linked_fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2 = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l18_8601e4b9fd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l21_5df930dc86_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22_ac72df1520_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l22_ac72df1520_8
                            value_11 = local_t2p_l21_5df930dc86_7
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                            if value_16:
                                value_18 = local_t2p_l17_abcbcd630c_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                                value_21 = not (value_20)
                                value_17 = value_21
                            value_22 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            try:
                                value_23 = local_t2p_l21_5df930dc86_7
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l22_ac72df1520_8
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
                                local_t2p_l23_70c7383ef8_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l20_414de710bd_3.get()
                                value_31 = value_30
                                if not value_30:
                                    value_32 = local_t2p_l23_70c7383ef8_28
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_33)
                                    value_35 = value_34 < 0.0
                                    value_31 = value_35
                                value_36 = value_31
                                if value_31:
                                    value_37 = local_t2p_l18_8601e4b9fd_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l23_70c7383ef8_28
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_38, value_40)
                                    value_36 = value_41
                                if value_36:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_42 = local_t2p_l18_8601e4b9fd_1.get()
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = local_t2p_l23_70c7383ef8_28
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            local_t2p_l24_80c640f929_46 = value_46
                                            _roots.scopes[-1].append(local_t2p_l24_80c640f929_46)
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l19_4c1a73dcb3_2.get()
                                            _stmt_stack[-1].append(value_48)
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                                            _stmt_stack[-1].append(value_50)
                                            if value_50 is None:
                                                raise PortableFault(1, None)
                                            value_51 = value_50.get()
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = local_t2p_l23_70c7383ef8_28
                                            value_53 = value_51.capacity
                                            try:
                                                value_51.cells.append(_Cell(value_52))
                                                value_54 = len(value_51.cells)
                                                value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                                if value_51.capacity != value_53:
                                                    value_51.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        with _roots.heap.statement_context:
                                            value_55 = local_t2p_l19_4c1a73dcb3_2.get()
                                            _stmt_stack[-1].append(value_55)
                                            if value_55 is None:
                                                raise PortableFault(1, None)
                                            value_56 = value_55.get()
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = (value_56._fields[4].get() if value_56._addressed & (1 << 4) else value_56._fields[4])
                                            _stmt_stack[-1].append(value_57)
                                            if value_57 is None:
                                                raise PortableFault(1, None)
                                            value_58 = value_57.get()
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l17_abcbcd630c_0.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = local_t2p_l24_80c640f929_46
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df(state, value_60, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = value_58.capacity
                                            try:
                                                value_58.cells.append(_Cell(value_63))
                                                value_65 = len(value_58.cells)
                                                value_58.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                                if value_58.capacity != value_64:
                                                    value_58.owner = object()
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
                                value_66 = local_t2p_l22_ac72df1520_8
                                value_67 = value_66 + 1.0
                                local_t2p_l22_ac72df1520_8 = value_67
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

def fn_t2p_rt_message_clone_ts_writeEntries_434_fb3e2cbbf2(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_writeEntries_434_fb3e2cbbf2"
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l29_4c5d1997b2_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l29_4c5d1997b2_5)
                    value_8 = value_7
                local_t2p_l30_f4b3324412_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l31_c45a39a612_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l31_c45a39a612_9
                            value_12 = local_t2p_l26_3953cfda15_1.get()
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
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l26_3953cfda15_1.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l31_c45a39a612_9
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
                                if value_28:
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = local_t2p_l30_f4b3324412_8.get()
                                        _stmt_stack[-1].append(value_29)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l26_3953cfda15_1.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                        _stmt_stack[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l31_c45a39a612_9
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
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = value_30.capacity
                                        try:
                                            value_30.cells.append(_Cell(value_38))
                                            value_40 = len(value_30.cells)
                                            value_30.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                            if value_30.capacity != value_39:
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
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l28_fa5f01525c_3.get()
                                        if value_41:
                                            def value_42():
                                                nonlocal local_t2p_l31_c45a39a612_9
                                                with _roots.heap.statement_context:
                                                    value_43 = local_t2p_l30_f4b3324412_8.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    if value_43 is None:
                                                        raise PortableFault(1, None)
                                                    value_44 = value_43.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = local_t2p_l26_3953cfda15_1.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = local_t2p_l31_c45a39a612_9
                                                    value_50 = value_49
                                                    if math.isnan(value_50):
                                                        value_50 = 0
                                                    elif math.isinf(value_50):
                                                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                                    else:
                                                        value_50 = int(value_50)
                                                    value_51 = int(value_50) & ((1 << 64) - 1)
                                                    if value_51 < 0 or value_51 >= len(value_48.cells):
                                                        raise PortableFault(1, None)
                                                    value_52 = value_48.cells[value_51].get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = value_44.capacity
                                                    try:
                                                        value_44.cells.append(_Cell(value_52))
                                                        value_54 = len(value_44.cells)
                                                        value_44.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                                        if value_44.capacity != value_53:
                                                            value_44.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_42()
                                        else:
                                            pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_55 = local_t2p_l31_c45a39a612_9
                                value_56 = value_55 + 1.0
                                local_t2p_l31_c45a39a612_9 = value_56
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
                    local_t2p_l32_adacdc6612_56 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_58 = local_t2p_l32_adacdc6612_56
                            value_59 = local_t2p_l30_f4b3324412_8.get()
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_61 = len(value_60.cells)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            value_63 = float(value_62)
                            value_64 = value_58 < value_63
                            value_65 = value_64
                            if value_64:
                                value_66 = local_t2p_l25_e68f9c066f_0.get()
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                                value_69 = not (value_68)
                                value_65 = value_69
                            value_70 = value_65
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_70:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l27_bbe1d21ecf_2.get()
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l25_e68f9c066f_0.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l30_f4b3324412_8.get()
                                _stmt_stack[-1].append(value_77)
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l32_adacdc6612_56
                                value_80 = value_79
                                if math.isnan(value_80):
                                    value_80 = 0
                                elif math.isinf(value_80):
                                    value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                else:
                                    value_80 = int(value_80)
                                value_81 = int(value_80) & ((1 << 64) - 1)
                                if value_81 < 0 or value_81 >= len(value_78.cells):
                                    raise PortableFault(1, None)
                                value_82 = value_78.cells[value_81].get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df(state, value_76, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_74.capacity
                                try:
                                    value_74.cells.append(_Cell(value_84))
                                    value_86 = len(value_74.cells)
                                    value_74.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                                    if value_74.capacity != value_85:
                                        value_74.owner = object()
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
                                value_87 = local_t2p_l32_adacdc6612_56
                                value_88 = value_87 + 1.0
                                local_t2p_l32_adacdc6612_56 = value_88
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

_linked_fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df = False
def fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1):
    "Generated function: fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df"
    global _linked_fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_6)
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
                value_7 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 1
                if value_9:
                    try:
                        value_10 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_1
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
                value_11 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 2
                if value_13:
                    try:
                        value_14 = local_t2p_l34_ff37ecc8ca_1.get()
                        if value_14.tag != 2:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15
                        value_17 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(2, (value_16,))
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 == 3
                if value_20:
                    try:
                        value_21 = local_t2p_l34_ff37ecc8ca_1.get()
                        if value_21.tag != 3:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = value_22
                        value_24 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(3, (value_23,))
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.tag
                value_27 = value_26 == 5
                if value_27:
                    try:
                        value_28 = local_t2p_l34_ff37ecc8ca_1.get()
                        if value_28.tag != 5:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = value_29
                        value_31 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(5, (value_30,))
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = value_32.tag
                value_34 = value_33 == 4
                if value_34:
                    try:
                        value_35 = local_t2p_l34_ff37ecc8ca_1.get()
                        if value_35.tag != 4:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        value_37 = value_36
                        value_38 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(4, (value_37,))
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = value_39.tag
                value_41 = value_40 == 6
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l34_ff37ecc8ca_1.get()
                        _stmt_stack[-1].append(value_42)
                        if value_42.tag != 6:
                            raise PortableFault(1, None)
                        value_43 = value_42._read(0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, value_44)
                        local_t2p_l35_b2aa569bbd_45 = value_45
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l35_b2aa569bbd_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_48)
                        value_50 = value_49 > 100.0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = _Cell("t2p: long Symbol clone diagnostics need native truncation")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_51)
                                _stmt_stack[-1].append(value_52)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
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
                        value_54 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l35_b2aa569bbd_45
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = fn_t2p_rt_message_clone_ts_reject_2002____2e27773213(state, value_55, value_57)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = value_59.tag
                value_61 = value_60 == 8
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("t2p: cloning a BigInt message value is not translated yet")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_62)
                        _stmt_stack[-1].append(value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_64)
                        return value_64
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
                value_65 = local_t2p_l34_ff37ecc8ca_1.get()
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = value_65._read(0)
                local_t2p_l36_817f2a98e4_66 = value_66
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_66)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l36_817f2a98e4_66
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[9].get() if value_69._addressed & (1 << 9) else value_69._fields[9])
                if value_70:
                    try:
                        value_71 = None
                        try:
                            value_73 = local_t2p_l33_2273933e52_0.get()
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_72 = value_74
                        except PortableFault as value_75:
                            value_71 = value_75
                            value_72 = None
                        if value_71 is not None:
                            raise value_71
                        value_72._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_76 = None
                        try:
                            value_78 = local_t2p_l33_2273933e52_0.get()
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_77 = value_79
                        except PortableFault as value_80:
                            value_76 = value_80
                            value_77 = None
                        if value_76 is not None:
                            raise value_76
                        value_77._cell(4).value = "Cannot clone object of unsupported type."
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_81 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_81)
                        return value_81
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
                value_82 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l36_817f2a98e4_66
                value_86 = -(1.0)
                if not isinstance(value_84, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_84.check(state._heap, value_85, 1, "t2p: invalid weak-table handle")
                value_87 = _roots.keep(value_84.entries.get(id(value_85)))
                if value_87 is None:
                    value_88 = value_86
                else:
                    value_88 = value_87[1]
                value_89 = _roots.keep(value_88)
                local_t2p_l37_91a9f6584d_89 = value_89
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l37_91a9f6584d_89
                value_92 = value_91 >= 0.0
                if value_92:
                    try:
                        value_93 = local_t2p_l37_91a9f6584d_89
                        value_94 = value_93
                        value_95 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(6, (value_94,))
                        _roots.operands[0].append(value_95)
                        return value_95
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
                value_96 = local_t2p_l36_817f2a98e4_66
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                value_98 = (value_97._fields[5].get() if value_97._addressed & (1 << 5) else value_97._fields[5])
                value_99 = _storage._copy_1ace6f09ebc9cd(value_98, False)
                local_t2p_l38_1ba6fabe56_99 = _roots.bind(_Cell(value_99))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _storage._read_tag_1ace6f09ebc9cd(value_101, _roots.operands[-1])
                value_103 = value_102 == 19
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l36_817f2a98e4_66
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = state.global_t2p_rt_message_clone_ts_weakMapPrototype_25354244e0.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_47f60a2a99.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("WeakMap")
                        _stmt_stack[-1].append(value_112)
                        value_113 = fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02(state, value_105, value_107, value_109, value_111, value_112)
                        _stmt_stack[-1].append(value_113)
                        _roots.operands[0].append(value_113)
                        return value_113
                    except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _storage._read_tag_1ace6f09ebc9cd(value_114, _roots.operands[-1])
                value_116 = value_115 == 20
                if value_116:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l36_817f2a98e4_66
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = state.global_t2p_rt_message_clone_ts_weakSetPrototype_77d1fd1dd4.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_7b92f80709.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("WeakSet")
                        _stmt_stack[-1].append(value_125)
                        value_126 = fn_t2p_rt_message_clone_ts_weakRejection_27_63dbd2db02(state, value_118, value_120, value_122, value_124, value_125)
                        _stmt_stack[-1].append(value_126)
                        _roots.operands[0].append(value_126)
                        return value_126
                    except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _storage._read_tag_1ace6f09ebc9cd(value_127, _roots.operands[-1])
                value_129 = value_128 == 5
                value_130 = value_129
                if value_129:
                    value_131 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_131)
                    if value_131.tag != 5:
                        raise PortableFault(1, None)
                    value_132 = value_131.cells[3].get()
                    value_133 = value_132 != ""
                    value_130 = value_133
                value_134 = value_130
                if value_130:
                    value_135 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_135)
                    if value_135.tag != 5:
                        raise PortableFault(1, None)
                    value_136 = value_135.cells[3].get()
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_137)
                    value_139 = value_138 <= 100.0
                    value_134 = value_139
                if value_134:
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l38_1ba6fabe56_99.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142.tag != 5:
                            raise PortableFault(1, None)
                        value_143 = value_142.cells[3].get()
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = fn_t2p_rt_message_clone_ts_reject_2002____2e27773213(state, value_141, value_144)
                        _stmt_stack[-1].append(value_145)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _storage._read_tag_1ace6f09ebc9cd(value_146, _roots.operands[-1])
                value_148 = value_147 == 21
                value_149 = value_148
                if value_148:
                    value_150 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_150)
                    if value_150.tag != 21:
                        raise PortableFault(1, None)
                    value_151 = value_150.cells[0].get()
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151.tag
                    value_153 = value_152 == 6
                    value_149 = value_153
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("[object Symbol]")
                        _stmt_stack[-1].append(value_156)
                        value_157 = fn_t2p_rt_message_clone_ts_reject_2002____2e27773213(state, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        _roots.operands[0].append(value_157)
                        return value_157
                    except (_Return, _Thrown) as _stmt_error:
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
                value_158 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _storage._read_tag_1ace6f09ebc9cd(value_158, _roots.operands[-1])
                value_160 = value_159 != 0
                value_161 = value_160
                if value_160:
                    value_162 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = _storage._read_tag_1ace6f09ebc9cd(value_162, _roots.operands[-1])
                    value_164 = value_163 != 3
                    value_161 = value_164
                value_165 = value_161
                if value_161:
                    value_166 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_166)
                    value_167 = _storage._read_tag_1ace6f09ebc9cd(value_166, _roots.operands[-1])
                    value_168 = value_167 != 17
                    value_165 = value_168
                value_169 = value_165
                if value_165:
                    value_170 = local_t2p_l38_1ba6fabe56_99.get()
                    _stmt_stack[-1].append(value_170)
                    value_171 = _storage._read_tag_1ace6f09ebc9cd(value_170, _roots.operands[-1])
                    value_172 = value_171 != 18
                    value_169 = value_172
                if value_169:
                    _stmt_stack.append([])
                    try:
                        value_173 = _Cell("t2p: message cloning needs an independently admitted object serialization protocol")
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_173)
                        _stmt_stack[-1].append(value_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_175 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_175)
                        return value_175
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
                value_176 = local_t2p_l33_2273933e52_0.get()
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
                if value_178 is None:
                    raise PortableFault(1, None)
                value_179 = value_178.get()
                value_180 = len(value_179.cells)
                value_181 = int(value_180) & ((1 << 64) - 1)
                value_182 = float(value_181)
                local_t2p_l39_f5e4bdac94_182 = value_182
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l40_8779ef86a9_183 = "ordinary"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_185)
                value_186 = _storage._read_tag_1ace6f09ebc9cd(value_185, _roots.operands[-1])
                value_187 = value_186 == 3
                if value_187:
                    try:
                        local_t2p_l40_8779ef86a9_183 = "array"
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
                value_188 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _storage._read_tag_1ace6f09ebc9cd(value_188, _roots.operands[-1])
                value_190 = value_189 == 17
                if value_190:
                    try:
                        local_t2p_l40_8779ef86a9_183 = "map"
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
                value_191 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _storage._read_tag_1ace6f09ebc9cd(value_191, _roots.operands[-1])
                value_193 = value_192 == 18
                if value_193:
                    try:
                        local_t2p_l40_8779ef86a9_183 = "set"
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
                        value_194 = local_t2p_l40_8779ef86a9_183
                        with _roots.heap.scope_context:
                            try:
                                value_195 = _Vector([], 0)
                                local_t2p_l41_2e65edf862_195 = _roots.bind(_Cell(value_195))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_197 = _roots.keep(local_t2p_l41_2e65edf862_195)
                            value_198 = value_197
                        with _roots.heap.scope_context:
                            try:
                                value_199 = _Vector([], 0)
                                local_t2p_l42_cf6373f4d7_199 = _roots.bind(_Cell(value_199))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_201 = _roots.keep(local_t2p_l42_cf6373f4d7_199)
                            value_202 = value_201
                        value_203 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageNode_10_5884f4806d(value_194, 0.0, False, value_198, value_202))
                        local_t2p_l43_afdf41e8b9_203 = _roots.bind(_Cell(value_203))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_205 = _roots.keep(local_t2p_l43_afdf41e8b9_203)
                    value_206 = value_205
                local_t2p_l44_98e87f3811_206 = _roots.bind(_Cell(value_206))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_208)
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208.get()
                _stmt_stack[-1].append(value_209)
                value_210 = (value_209._fields[2].get() if value_209._addressed & (1 << 2) else value_209._fields[2])
                _stmt_stack[-1].append(value_210)
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210.get()
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l44_98e87f3811_206.get()
                _stmt_stack[-1].append(value_212)
                value_213 = value_211.capacity
                try:
                    value_211.cells.append(_Cell(value_212))
                    value_214 = len(value_211.cells)
                    value_211.capacity = value_213 if value_214 <= value_213 else max(value_214, max(1, value_213 * 2))
                    if value_211.capacity != value_213:
                        value_211.owner = object()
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
                value_215 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_215)
                if value_215 is None:
                    raise PortableFault(1, None)
                value_216 = value_215.get()
                _stmt_stack[-1].append(value_216)
                value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                _stmt_stack[-1].append(value_217)
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _stmt_stack[-1].append(value_218)
                value_219 = local_t2p_l36_817f2a98e4_66
                value_220 = value_218.capacity
                try:
                    value_218.cells.append(_Cell(value_219))
                    value_221 = len(value_218.cells)
                    value_218.capacity = value_220 if value_221 <= value_220 else max(value_221, max(1, value_220 * 2))
                    if value_218.capacity != value_220:
                        value_218.owner = object()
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
                value_222 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_222)
                if value_222 is None:
                    raise PortableFault(1, None)
                value_223 = value_222.get()
                _stmt_stack[-1].append(value_223)
                value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                _stmt_stack[-1].append(value_224)
                value_225 = local_t2p_l36_817f2a98e4_66
                value_226 = local_t2p_l39_f5e4bdac94_182
                if not isinstance(value_224, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_224.check(state._heap, value_225, 1, "t2p: invalid weak-table handle")
                value_224.set_entry(value_225, value_226)
            except (_Return, _Thrown) as _stmt_error:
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
                value_227 = local_t2p_l38_1ba6fabe56_99.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _storage._read_tag_1ace6f09ebc9cd(value_227, _roots.operands[-1])
                value_229 = value_228 == 0
                if value_229:
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l33_2273933e52_0.get()
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = local_t2p_l34_ff37ecc8ca_1.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l44_98e87f3811_206.get()
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(True)
                        _stmt_stack[-1].append(value_236)
                        value_237 = fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2(state, value_231, value_233, value_235, value_236)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_238 = local_t2p_l38_1ba6fabe56_99.get()
                        _stmt_stack[-1].append(value_238)
                        value_239 = _storage._read_tag_1ace6f09ebc9cd(value_238, _roots.operands[-1])
                        value_240 = value_239 == 3
                        if value_240:
                            try:
                                value_241 = None
                                try:
                                    value_243 = local_t2p_l44_98e87f3811_206.get()
                                    if value_243 is None:
                                        raise PortableFault(1, None)
                                    value_244 = value_243.get()
                                    value_242 = value_244
                                except PortableFault as value_245:
                                    value_241 = value_245
                                    value_242 = None
                                value_246 = local_t2p_l38_1ba6fabe56_99.get()
                                if value_246.tag != 3:
                                    raise PortableFault(1, None)
                                value_247 = value_246.cells[2].get()
                                if value_247 is None:
                                    raise PortableFault(1, None)
                                value_248 = value_247.get()
                                value_249 = (value_248._fields[0].get() if value_248._addressed & (1 << 0) else value_248._fields[0])
                                if value_241 is not None:
                                    raise value_241
                                value_242._cell(1).value = value_249
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_250 = None
                                try:
                                    value_252 = local_t2p_l44_98e87f3811_206.get()
                                    if value_252 is None:
                                        raise PortableFault(1, None)
                                    value_253 = value_252.get()
                                    value_251 = value_253
                                except PortableFault as value_254:
                                    value_250 = value_254
                                    value_251 = None
                                value_255 = local_t2p_l38_1ba6fabe56_99.get()
                                if value_255.tag != 3:
                                    raise PortableFault(1, None)
                                value_256 = value_255.cells[2].get()
                                if value_256 is None:
                                    raise PortableFault(1, None)
                                value_257 = value_256.get()
                                value_258 = (value_257._fields[1].get() if value_257._addressed & (1 << 1) else value_257._fields[1])
                                if value_250 is not None:
                                    raise value_250
                                value_251._cell(2).value = value_258
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_259 = local_t2p_l44_98e87f3811_206.get()
                                _stmt_stack[-1].append(value_259)
                                if value_259 is None:
                                    raise PortableFault(1, None)
                                value_260 = value_259.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = (value_260._fields[2].get() if value_260._addressed & (1 << 2) else value_260._fields[2])
                                if value_261:
                                    with _roots.heap.statement_context:
                                        def value_262():
                                            nonlocal local_t2p_l37_91a9f6584d_89, local_t2p_l39_f5e4bdac94_182, local_t2p_l40_8779ef86a9_183
                                            try:
                                                local_t2p_l45_43479e4ff3_262 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_264 = local_t2p_l45_43479e4ff3_262
                                                        value_265 = local_t2p_l44_98e87f3811_206.get()
                                                        if value_265 is None:
                                                            raise PortableFault(1, None)
                                                        value_266 = value_265.get()
                                                        value_267 = (value_266._fields[1].get() if value_266._addressed & (1 << 1) else value_266._fields[1])
                                                        value_268 = value_264 < value_267
                                                        value_269 = value_268
                                                        if value_268:
                                                            value_270 = local_t2p_l33_2273933e52_0.get()
                                                            if value_270 is None:
                                                                raise PortableFault(1, None)
                                                            value_271 = value_270.get()
                                                            value_272 = (value_271._fields[3].get() if value_271._addressed & (1 << 3) else value_271._fields[3])
                                                            value_273 = not (value_272)
                                                            value_269 = value_273
                                                        value_274 = value_269
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_274:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_275 = local_t2p_l45_43479e4ff3_262
                                                            value_276 = local_t2p_l38_1ba6fabe56_99.get()
                                                            _stmt_stack[-1].append(value_276)
                                                            if value_276.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_277 = value_276.cells[0].get()
                                                            _stmt_stack[-1].append(value_277)
                                                            if value_277 is None:
                                                                raise PortableFault(1, None)
                                                            value_278 = value_277.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = len(value_278.cells)
                                                            value_280 = int(value_279) & ((1 << 64) - 1)
                                                            value_281 = float(value_280)
                                                            value_282 = value_275 < value_281
                                                            value_283 = value_282
                                                            if value_282:
                                                                value_284 = local_t2p_l38_1ba6fabe56_99.get()
                                                                _stmt_stack[-1].append(value_284)
                                                                if value_284.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_285 = value_284.cells[1].get()
                                                                _stmt_stack[-1].append(value_285)
                                                                if value_285 is None:
                                                                    raise PortableFault(1, None)
                                                                value_286 = value_285.get()
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = local_t2p_l45_43479e4ff3_262
                                                                value_288 = value_287
                                                                if math.isnan(value_288):
                                                                    value_288 = 0
                                                                elif math.isinf(value_288):
                                                                    value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                                                                else:
                                                                    value_288 = int(value_288)
                                                                value_289 = int(value_288) & ((1 << 64) - 1)
                                                                if value_289 < 0 or value_289 >= len(value_286.cells):
                                                                    raise PortableFault(1, None)
                                                                value_290 = value_286.cells[value_289].get()
                                                                value_283 = value_290
                                                            if value_283:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_291 = local_t2p_l38_1ba6fabe56_99.get()
                                                                        if value_291.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_292 = value_291.cells[0].get()
                                                                        if value_292 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_293 = value_292.get()
                                                                        value_294 = local_t2p_l45_43479e4ff3_262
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
                                                                        local_t2p_l46_1d7e83e9bb_297 = value_297
                                                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_297)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_299 = local_t2p_l44_98e87f3811_206.get()
                                                                        _stmt_stack[-1].append(value_299)
                                                                        if value_299 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_300 = value_299.get()
                                                                        _stmt_stack[-1].append(value_300)
                                                                        value_301 = (value_300._fields[3].get() if value_300._addressed & (1 << 3) else value_300._fields[3])
                                                                        _stmt_stack[-1].append(value_301)
                                                                        if value_301 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_302 = value_301.get()
                                                                        _stmt_stack[-1].append(value_302)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_303 = local_t2p_l45_43479e4ff3_262
                                                                                local_t2p_l47_e24738c294_303 = value_303
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_305 = local_t2p_l47_e24738c294_303
                                                                            value_306 = value_305 == 0.0
                                                                            if value_306:
                                                                                value_307 = "0"
                                                                            else:
                                                                                value_308 = local_t2p_l47_e24738c294_303
                                                                                value_309 = _roots.keep(_t2p_float_text(value_308, 64, "Decimal"))
                                                                                value_307 = value_309
                                                                            value_310 = _roots.keep(value_307)
                                                                        value_311 = "" + value_310
                                                                        value_312 = value_302.capacity
                                                                        try:
                                                                            value_302.cells.append(_Cell(value_311))
                                                                            value_313 = len(value_302.cells)
                                                                            value_302.capacity = value_312 if value_313 <= value_312 else max(value_313, max(1, value_312 * 2))
                                                                            if value_302.capacity != value_312:
                                                                                value_302.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                    with _roots.heap.statement_context:
                                                                        value_314 = local_t2p_l44_98e87f3811_206.get()
                                                                        _stmt_stack[-1].append(value_314)
                                                                        if value_314 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_315 = value_314.get()
                                                                        _stmt_stack[-1].append(value_315)
                                                                        value_316 = (value_315._fields[4].get() if value_315._addressed & (1 << 4) else value_315._fields[4])
                                                                        _stmt_stack[-1].append(value_316)
                                                                        if value_316 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_317 = value_316.get()
                                                                        _stmt_stack[-1].append(value_317)
                                                                        value_318 = local_t2p_l33_2273933e52_0.get()
                                                                        _stmt_stack[-1].append(value_318)
                                                                        value_319 = _Cell(value_318)
                                                                        _stmt_stack[-1].append(value_319)
                                                                        value_320 = local_t2p_l46_1d7e83e9bb_297
                                                                        value_321 = _Cell(value_320)
                                                                        _stmt_stack[-1].append(value_321)
                                                                        value_322 = fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df(state, value_319, value_321)
                                                                        _stmt_stack[-1].append(value_322)
                                                                        value_323 = value_317.capacity
                                                                        try:
                                                                            value_317.cells.append(_Cell(value_322))
                                                                            value_324 = len(value_317.cells)
                                                                            value_317.capacity = value_323 if value_324 <= value_323 else max(value_324, max(1, value_323 * 2))
                                                                            if value_317.capacity != value_323:
                                                                                value_317.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_325 = local_t2p_l45_43479e4ff3_262
                                                            value_326 = value_325 + 1.0
                                                            local_t2p_l45_43479e4ff3_262 = value_326
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_262()
                                    _stmt_stack.append([])
                                    try:
                                        value_327 = local_t2p_l33_2273933e52_0.get()
                                        _stmt_stack[-1].append(value_327)
                                        if value_327 is None:
                                            raise PortableFault(1, None)
                                        value_328 = value_327.get()
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = (value_328._fields[3].get() if value_328._addressed & (1 << 3) else value_328._fields[3])
                                        value_330 = not (value_329)
                                        if value_330:
                                            def value_331():
                                                nonlocal local_t2p_l37_91a9f6584d_89, local_t2p_l39_f5e4bdac94_182, local_t2p_l40_8779ef86a9_183
                                                _stmt_stack.append([])
                                                try:
                                                    value_332 = local_t2p_l33_2273933e52_0.get()
                                                    _stmt_stack[-1].append(value_332)
                                                    value_333 = _Cell(value_332)
                                                    _stmt_stack[-1].append(value_333)
                                                    value_334 = local_t2p_l34_ff37ecc8ca_1.get()
                                                    _stmt_stack[-1].append(value_334)
                                                    value_335 = _Cell(value_334)
                                                    _stmt_stack[-1].append(value_335)
                                                    value_336 = local_t2p_l44_98e87f3811_206.get()
                                                    _stmt_stack[-1].append(value_336)
                                                    value_337 = _Cell(value_336)
                                                    _stmt_stack[-1].append(value_337)
                                                    value_338 = _Cell(False)
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2(state, value_333, value_335, value_337, value_338)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_331()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_340 = local_t2p_l33_2273933e52_0.get()
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = _Cell(value_340)
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = local_t2p_l34_ff37ecc8ca_1.get()
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = local_t2p_l44_98e87f3811_206.get()
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _Cell(value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(True)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = fn_t2p_rt_message_clone_ts_properties_3770__a138adfbe2(state, value_341, value_343, value_345, value_346)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_348 = local_t2p_l38_1ba6fabe56_99.get()
                                _stmt_stack[-1].append(value_348)
                                value_349 = _storage._read_tag_1ace6f09ebc9cd(value_348, _roots.operands[-1])
                                value_350 = value_349 == 17
                                if value_350:
                                    _stmt_stack.append([])
                                    try:
                                        value_351 = local_t2p_l33_2273933e52_0.get()
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = local_t2p_l38_1ba6fabe56_99.get()
                                        _stmt_stack[-1].append(value_353)
                                        if value_353.tag != 17:
                                            raise PortableFault(1, None)
                                        value_354 = value_353.cells[0].get()
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = local_t2p_l44_98e87f3811_206.get()
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = _Cell(True)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = fn_t2p_rt_message_clone_ts_writeEntries_434_fb3e2cbbf2(state, value_352, value_355, value_357, value_358)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_360 = local_t2p_l38_1ba6fabe56_99.get()
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _storage._read_tag_1ace6f09ebc9cd(value_360, _roots.operands[-1])
                                        value_362 = value_361 == 18
                                        if value_362:
                                            def value_363():
                                                nonlocal local_t2p_l37_91a9f6584d_89, local_t2p_l39_f5e4bdac94_182, local_t2p_l40_8779ef86a9_183
                                                with _roots.heap.statement_context:
                                                    value_364 = local_t2p_l33_2273933e52_0.get()
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = local_t2p_l38_1ba6fabe56_99.get()
                                                    _stmt_stack[-1].append(value_366)
                                                    if value_366.tag != 18:
                                                        raise PortableFault(1, None)
                                                    value_367 = value_366.cells[0].get()
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = _Cell(value_367)
                                                    _stmt_stack[-1].append(value_368)
                                                    value_369 = local_t2p_l44_98e87f3811_206.get()
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = _Cell(False)
                                                    _stmt_stack[-1].append(value_371)
                                                    value_372 = fn_t2p_rt_message_clone_ts_writeEntries_434_fb3e2cbbf2(state, value_365, value_368, value_370, value_371)
                                            value_363()
                                        else:
                                            pass
            try:
                value_373 = local_t2p_l39_f5e4bdac94_182
                value_374 = value_373
                value_375 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(6, (value_374,))
                _roots.operands[0].append(value_375)
                return value_375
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

def fn_t2p_rt_message_clone_ts_jsMessageWrite_8_3e9bd0a505(state, local_t2p_l48_6e13c3f6c3_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageWrite_8_3e9bd0a505"
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _roots.keep(_WeakMap(state._heap))
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l49_dfa465f779_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l49_dfa465f779_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l50_a93244f920_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l50_a93244f920_7)
                            value_10 = value_9
                        value_11 = _roots.keep(Type_t2p_rt_message_clone_ts_Writer_1577____b5e450982c(value_2, value_6, value_10, False, ""))
                        local_t2p_l51_495981ac44_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l51_495981ac44_11)
                    value_14 = value_13
                local_t2p_l52_4223434bf1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l52_4223434bf1_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_message_clone_ts_writeValue_4889__135e70f5df(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l53_5fc9cb59f5_20 = value_20
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l52_4223434bf1_14
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                if value_24:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l52_4223434bf1_14
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_28 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                                        _stmt_stack[-1].append(value_28)
                                        def value_29():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_30 = _Vector([], 0)
                                                    local_t2p_l54_0591951947_30 = _roots.bind(_Cell(value_30))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_32 = _roots.keep(local_t2p_l54_0591951947_30)
                                                value_33 = value_32
                                            return value_33
                                        value_34 = _roots.keep(value_29())
                                        value_35 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageSnapsho_f73f947c36(value_28, value_34))
                                        local_t2p_l55_88de113ff7_35 = _roots.bind(_Cell(value_35))
                                    value_37 = _roots.keep(local_t2p_l55_88de113ff7_35)
                                    value_38 = value_37
                                value_39 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_5b0637f605(False, value_38, value_27))
                                local_t2p_l56_3eec12e389_39 = _roots.bind(_Cell(value_39))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = _roots.keep(local_t2p_l56_3eec12e389_39)
                            value_42 = value_41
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_43 = local_t2p_l53_5fc9cb59f5_20
                                value_44 = local_t2p_l52_4223434bf1_14
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                value_47 = Type_t2p_rt_message_clone_ts_JsMessageSnapsho_f73f947c36(value_43, value_46)
                                local_t2p_l57_b6d032597d_47 = _roots.bind(_Cell(value_47))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l57_b6d032597d_47)
                            value_50 = value_49
                        value_51 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_5b0637f605(True, value_50, ""))
                        local_t2p_l58_6c79e4146d_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l58_6c79e4146d_51)
                    value_54 = value_53
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb = False
def fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1):
    "Generated function: fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb"
    global _linked_fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 6
                if value_5:
                    try:
                        value_6 = local_t2p_l60_9f8a8b22eb_1.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = local_t2p_l59_1390630493_0.get()
                        if value_8.tag != 6:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        value_10 = value_9
                        if math.isnan(value_10):
                            value_10 = 0
                        elif math.isinf(value_10):
                            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                        else:
                            value_10 = int(value_10)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        if value_11 < 0 or value_11 >= len(value_7.cells):
                            raise PortableFault(1, None)
                        value_12 = value_7.cells[value_11].get()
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
                value_13 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = value_13.tag
                value_15 = value_14 == 0
                if value_15:
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17.tag
                value_19 = value_18 == 1
                if value_19:
                    try:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_20)
                        return value_20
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
                value_21 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = value_21.tag
                value_23 = value_22 == 2
                if value_23:
                    try:
                        value_24 = local_t2p_l59_1390630493_0.get()
                        if value_24.tag != 2:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _roots.operands[0].append(value_27)
                        return value_27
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
                value_28 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = value_28.tag
                value_30 = value_29 == 3
                if value_30:
                    try:
                        value_31 = local_t2p_l59_1390630493_0.get()
                        if value_31.tag != 3:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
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
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = value_35.tag
                value_37 = value_36 == 5
                if value_37:
                    try:
                        value_38 = local_t2p_l59_1390630493_0.get()
                        if value_38.tag != 5:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, (value_40,))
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
            try:
                value_42 = local_t2p_l59_1390630493_0.get()
                if value_42.tag != 4:
                    raise PortableFault(1, None)
                value_43 = value_42._read(0)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                _roots.operands[0].append(value_45)
                return value_45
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

def fn_t2p_rt_message_clone_ts_readEntries_9770_8c134ce015(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_readEntries_9770_8c134ce015"
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l64_adcd6ff785_3.get()
                if value_5:
                    value_6 = 2.0
                else:
                    value_6 = 1.0
                local_t2p_l65_f9c133897b_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l66_5e235f308e_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l66_5e235f308e_7
                            value_10 = local_t2p_l62_b3013a9588_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l62_b3013a9588_1.get()
                                    _stmt_stack[-1].append(value_19)
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                                    _stmt_stack[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l66_5e235f308e_7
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
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l63_db453540ac_2.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb(state, value_27, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l67_c324e1f797_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l67_c324e1f797_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l67_c324e1f797_30
                                    value_37 = value_35.capacity
                                    try:
                                        value_35.cells.append(_Cell(value_36))
                                        value_38 = len(value_35.cells)
                                        value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                        if value_35.capacity != value_37:
                                            value_35.owner = object()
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
                                    value_39 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l64_adcd6ff785_3.get()
                                    if value_43:
                                        value_45 = local_t2p_l62_b3013a9588_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l66_5e235f308e_7
                                        value_50 = value_49 + 1.0
                                        value_51 = value_50
                                        if math.isnan(value_51):
                                            value_51 = 0
                                        elif math.isinf(value_51):
                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                        else:
                                            value_51 = int(value_51)
                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                        if value_52 < 0 or value_52 >= len(value_48.cells):
                                            raise PortableFault(1, None)
                                        value_53 = value_48.cells[value_52].get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l63_db453540ac_2.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb(state, value_54, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_44 = value_57
                                    else:
                                        value_58 = local_t2p_l67_c324e1f797_30
                                        value_44 = value_58
                                    value_59 = value_42.capacity
                                    try:
                                        value_42.cells.append(_Cell(value_44))
                                        value_60 = len(value_42.cells)
                                        value_42.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                                        if value_42.capacity != value_59:
                                            value_42.owner = object()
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
                                    value_61 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                    _stmt_stack[-1].append(value_63)
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = value_64.capacity
                                    try:
                                        value_64.cells.append(_Cell(True))
                                        value_66 = len(value_64.cells)
                                        value_64.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                        if value_64.capacity != value_65:
                                            value_64.owner = object()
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
                                    value_67 = None
                                    try:
                                        value_69 = local_t2p_l61_2f58a2b6a6_0.get()
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        value_68 = value_70
                                    except PortableFault as value_71:
                                        value_67 = value_71
                                        value_68 = None
                                    value_72 = local_t2p_l61_2f58a2b6a6_0.get()
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                                    value_75 = value_74 + 1.0
                                    if value_67 is not None:
                                        raise value_67
                                    value_68._cell(3).value = value_75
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
                                value_76 = local_t2p_l66_5e235f308e_7
                                value_77 = local_t2p_l65_f9c133897b_6
                                value_78 = value_76 + value_77
                                local_t2p_l66_5e235f308e_7 = value_78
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

_linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67 = False
def fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67(state, local_t2p_l68_7c1e8a52bd_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67"
    global _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l69_b7c6e616fa_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l69_b7c6e616fa_2)
                    value_5 = value_4
                local_t2p_l70_df915044d4_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l71_410ee583b3_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l71_410ee583b3_6
                            value_9 = local_t2p_l68_7c1e8a52bd_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_8 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l68_7c1e8a52bd_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = local_t2p_l71_410ee583b3_6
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
                                    local_t2p_l72_8a8b358134_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_27 = local_t2p_l72_8a8b358134_25.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                    value_30 = value_29 == "array"
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l71_410ee583b3_6
                                            try:
                                                value_32 = local_t2p_l72_8a8b358134_25.get()
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                                local_t2p_l73_0c46b7f83c_34 = value_34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l74_dfd2936577_35 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_37 = local_t2p_l74_dfd2936577_35
                                                            value_38 = local_t2p_l72_8a8b358134_25.get()
                                                            if value_38 is None:
                                                                raise PortableFault(1, None)
                                                            value_39 = value_38.get()
                                                            value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                            value_41 = value_37 < value_40
                                                            value_42 = value_41
                                                            if value_41:
                                                                value_43 = local_t2p_l73_0c46b7f83c_34
                                                                value_42 = value_43
                                                            value_44 = value_42
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_44:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_45 = local_t2p_l74_dfd2936577_35
                                                                value_46 = local_t2p_l72_8a8b358134_25.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                if value_46 is None:
                                                                    raise PortableFault(1, None)
                                                                value_47 = value_46.get()
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                                                                _stmt_stack[-1].append(value_48)
                                                                if value_48 is None:
                                                                    raise PortableFault(1, None)
                                                                value_49 = value_48.get()
                                                                _stmt_stack[-1].append(value_49)
                                                                value_50 = len(value_49.cells)
                                                                value_51 = int(value_50) & ((1 << 64) - 1)
                                                                value_52 = float(value_51)
                                                                value_53 = value_45 >= value_52
                                                                value_54 = value_53
                                                                if not value_53:
                                                                    value_55 = local_t2p_l72_8a8b358134_25.get()
                                                                    _stmt_stack[-1].append(value_55)
                                                                    if value_55 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_56 = value_55.get()
                                                                    _stmt_stack[-1].append(value_56)
                                                                    value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                                                    _stmt_stack[-1].append(value_57)
                                                                    if value_57 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_58 = value_57.get()
                                                                    _stmt_stack[-1].append(value_58)
                                                                    value_59 = local_t2p_l74_dfd2936577_35
                                                                    value_60 = value_59
                                                                    if math.isnan(value_60):
                                                                        value_60 = 0
                                                                    elif math.isinf(value_60):
                                                                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                                    else:
                                                                        value_60 = int(value_60)
                                                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                                                    if value_61 < 0 or value_61 >= len(value_58.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_62 = value_58.cells[value_61].get()
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_63 = local_t2p_l74_dfd2936577_35
                                                                            local_t2p_l75_8904cfc5f1_63 = value_63
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_65 = local_t2p_l75_8904cfc5f1_63
                                                                        value_66 = value_65 == 0.0
                                                                        if value_66:
                                                                            value_67 = "0"
                                                                        else:
                                                                            value_68 = local_t2p_l75_8904cfc5f1_63
                                                                            value_69 = _roots.keep(_t2p_float_text(value_68, 64, "Decimal"))
                                                                            value_67 = value_69
                                                                        value_70 = _roots.keep(value_67)
                                                                    value_71 = "" + value_70
                                                                    value_72 = value_62 != value_71
                                                                    value_54 = value_72
                                                                if value_54:
                                                                    try:
                                                                        local_t2p_l73_0c46b7f83c_34 = False
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_73 = local_t2p_l74_dfd2936577_35
                                                                value_74 = value_73 + 1.0
                                                                local_t2p_l74_dfd2936577_35 = value_74
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            with _roots.heap.statement_context:
                                                value_75 = local_t2p_l73_0c46b7f83c_34
                                                if value_75:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_76 = _Vector([], 0)
                                                                    local_t2p_l76_7abea40ec6_76 = _roots.bind(_Cell(value_76))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_78 = _roots.keep(local_t2p_l76_7abea40ec6_76)
                                                                value_79 = value_78
                                                            local_t2p_l77_93acd82ba8_79 = value_79
                                                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_79)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l78_74f2c69a00_80 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_82 = local_t2p_l78_74f2c69a00_80
                                                                        value_83 = local_t2p_l72_8a8b358134_25.get()
                                                                        if value_83 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_84 = value_83.get()
                                                                        value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                                                        value_86 = value_82 < value_85
                                                                        value_87 = value_86
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_87:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_88 = local_t2p_l77_93acd82ba8_79
                                                                            if value_88 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_89 = value_88.get()
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_90)
                                                                            value_91 = value_89.capacity
                                                                            try:
                                                                                value_89.cells.append(_Cell(value_90))
                                                                                value_92 = len(value_89.cells)
                                                                                value_89.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                                                                                if value_89.capacity != value_91:
                                                                                    value_89.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_93 = local_t2p_l78_74f2c69a00_80
                                                                            value_94 = value_93 + 1.0
                                                                            local_t2p_l78_74f2c69a00_80 = value_94
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_95 = local_t2p_l70_df915044d4_5.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            if value_95 is None:
                                                                raise PortableFault(1, None)
                                                            value_96 = value_95.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = local_t2p_l77_93acd82ba8_79
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = value_96.capacity
                                                            try:
                                                                value_96.cells.append(_Cell(value_99))
                                                                value_101 = len(value_96.cells)
                                                                value_96.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                if value_96.capacity != value_100:
                                                                    value_96.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_102 = local_t2p_l70_df915044d4_5.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        if value_102 is None:
                                                            raise PortableFault(1, None)
                                                        value_103 = value_102.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = local_t2p_l72_8a8b358134_25.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_105 = value_104.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026(state, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = value_103.capacity
                                                        try:
                                                            value_103.cells.append(_Cell(value_108))
                                                            value_110 = len(value_103.cells)
                                                            value_103.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                                            if value_103.capacity != value_109:
                                                                value_103.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                        value_31()
                                    else:
                                        def value_111():
                                            nonlocal local_t2p_l71_410ee583b3_6
                                            with _roots.heap.statement_context:
                                                value_112 = local_t2p_l72_8a8b358134_25.get()
                                                _stmt_stack[-1].append(value_112)
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                                value_115 = value_114 == "map"
                                                value_116 = value_115
                                                if not value_115:
                                                    value_117 = local_t2p_l72_8a8b358134_25.get()
                                                    _stmt_stack[-1].append(value_117)
                                                    if value_117 is None:
                                                        raise PortableFault(1, None)
                                                    value_118 = value_117.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                                    value_120 = value_119 == "set"
                                                    value_116 = value_120
                                                if value_116:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_121 = _Vector([], 0)
                                                                            local_t2p_l79_e582939d8a_121 = _roots.bind(_Cell(value_121))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_123 = _roots.keep(local_t2p_l79_e582939d8a_121)
                                                                        value_124 = value_123
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_125 = _Vector([], 0)
                                                                            local_t2p_l80_57d75c6e32_125 = _roots.bind(_Cell(value_125))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_127 = _roots.keep(local_t2p_l80_57d75c6e32_125)
                                                                        value_128 = value_127
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_129 = _Vector([], 0)
                                                                            local_t2p_l81_ac80d6242e_129 = _roots.bind(_Cell(value_129))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_131 = _roots.keep(local_t2p_l81_ac80d6242e_129)
                                                                        value_132 = value_131
                                                                    value_133 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14078____93d06fd756(value_124, value_128, value_132, 0.0))
                                                                    local_t2p_l82_620cd159b2_133 = _roots.bind(_Cell(value_133))
                                                                value_135 = _roots.keep(local_t2p_l82_620cd159b2_133)
                                                                value_136 = value_135
                                                            local_t2p_l83_8862fa430a_136 = value_136
                                                            _roots.scopes[-1].append(local_t2p_l83_8862fa430a_136)
                                                        with _roots.heap.statement_context:
                                                            value_138 = local_t2p_l70_df915044d4_5.get()
                                                            _stmt_stack[-1].append(value_138)
                                                            if value_138 is None:
                                                                raise PortableFault(1, None)
                                                            value_139 = value_138.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = local_t2p_l72_8a8b358134_25.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                            value_143 = value_142 == "map"
                                                            if value_143:
                                                                value_145 = state.global_t2p_rt_message_clone_ts_mapPrototype_883_4ec52a19a3.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_144 = value_145
                                                            else:
                                                                value_146 = state.global_t2p_rt_message_clone_ts_setPrototype_889_1d32948741.get()
                                                                _stmt_stack[-1].append(value_146)
                                                                value_144 = value_146
                                                            value_147 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = local_t2p_l72_8a8b358134_25.get()
                                                            _stmt_stack[-1].append(value_148)
                                                            if value_148 is None:
                                                                raise PortableFault(1, None)
                                                            value_149 = value_148.get()
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                            value_151 = value_150 == "map"
                                                            if value_151:
                                                                value_153 = local_t2p_l83_8862fa430a_136
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, [value_154])
                                                                _stmt_stack[-1].append(value_155)
                                                                value_152 = value_155
                                                            else:
                                                                value_156 = local_t2p_l83_8862fa430a_136
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(18, [value_157])
                                                                _stmt_stack[-1].append(value_158)
                                                                value_152 = value_158
                                                            value_159 = _Cell(value_152)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_147, value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = value_139.capacity
                                                            try:
                                                                value_139.cells.append(_Cell(value_162))
                                                                value_164 = len(value_139.cells)
                                                                value_139.capacity = value_163 if value_164 <= value_163 else max(value_164, max(1, value_163 * 2))
                                                                if value_139.capacity != value_163:
                                                                    value_139.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_165 = local_t2p_l70_df915044d4_5.get()
                                                        _stmt_stack[-1].append(value_165)
                                                        if value_165 is None:
                                                            raise PortableFault(1, None)
                                                        value_166 = value_165.get()
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = value_166.capacity
                                                        try:
                                                            value_166.cells.append(_Cell(value_167))
                                                            value_169 = len(value_166.cells)
                                                            value_166.capacity = value_168 if value_169 <= value_168 else max(value_169, max(1, value_168 * 2))
                                                            if value_166.capacity != value_168:
                                                                value_166.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                        value_111()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_170 = local_t2p_l71_410ee583b3_6
                                value_171 = value_170 + 1.0
                                local_t2p_l71_410ee583b3_6 = value_171
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l84_b80febd6a6_171 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_173 = local_t2p_l84_b80febd6a6_171
                            value_174 = local_t2p_l68_7c1e8a52bd_0.get()
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174.get()
                            value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_178 = len(value_177.cells)
                            value_179 = int(value_178) & ((1 << 64) - 1)
                            value_180 = float(value_179)
                            value_181 = value_173 < value_180
                            value_182 = value_181
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_182:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_183 = local_t2p_l68_7c1e8a52bd_0.get()
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    value_187 = local_t2p_l84_b80febd6a6_171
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
                                    local_t2p_l85_d19e62c43f_190 = _roots.bind(_Cell(value_190))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_192 = local_t2p_l70_df915044d4_5.get()
                                    if value_192 is None:
                                        raise PortableFault(1, None)
                                    value_193 = value_192.get()
                                    value_194 = local_t2p_l84_b80febd6a6_171
                                    value_195 = value_194
                                    if math.isnan(value_195):
                                        value_195 = 0
                                    elif math.isinf(value_195):
                                        value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                                    else:
                                        value_195 = int(value_195)
                                    value_196 = int(value_195) & ((1 << 64) - 1)
                                    if value_196 < 0 or value_196 >= len(value_193.cells):
                                        raise PortableFault(1, None)
                                    value_197 = value_193.cells[value_196].get()
                                    local_t2p_l86_e42fdd540d_197 = _roots.bind(_Cell(value_197))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l86_e42fdd540d_197.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = value_199.tag
                                    value_201 = value_200 != 7
                                    if value_201:
                                        def value_202():
                                            nonlocal local_t2p_l84_b80febd6a6_171
                                            _stmt_stack.append([])
                                            try:
                                                value_203 = _Cell("t2p: invalid private message allocation")
                                                _stmt_stack[-1].append(value_203)
                                                value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_203)
                                                _stmt_stack[-1].append(value_204)
                                                _roots.operands[0].append(value_204)
                                                return (value_204,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_202()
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
                                    value_205 = local_t2p_l86_e42fdd540d_197.get()
                                    if value_205.tag != 7:
                                        raise PortableFault(1, None)
                                    value_206 = value_205._read(0)
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    value_208 = (value_207._fields[5].get() if value_207._addressed & (1 << 5) else value_207._fields[5])
                                    value_209 = _storage._copy_1ace6f09ebc9cd(value_208, False)
                                    local_t2p_l87_b8501ed3b0_209 = _roots.bind(_Cell(value_209))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_211 = local_t2p_l87_b8501ed3b0_209.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _storage._read_tag_1ace6f09ebc9cd(value_211, _roots.operands[-1])
                                    value_213 = value_212 == 17
                                    if value_213:
                                        def value_214():
                                            nonlocal local_t2p_l84_b80febd6a6_171
                                            _stmt_stack.append([])
                                            try:
                                                value_215 = local_t2p_l87_b8501ed3b0_209.get()
                                                _stmt_stack[-1].append(value_215)
                                                if value_215.tag != 17:
                                                    raise PortableFault(1, None)
                                                value_216 = value_215.cells[0].get()
                                                _stmt_stack[-1].append(value_216)
                                                value_217 = _Cell(value_216)
                                                _stmt_stack[-1].append(value_217)
                                                value_218 = local_t2p_l85_d19e62c43f_190.get()
                                                _stmt_stack[-1].append(value_218)
                                                value_219 = _Cell(value_218)
                                                _stmt_stack[-1].append(value_219)
                                                value_220 = local_t2p_l70_df915044d4_5.get()
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = _Cell(value_220)
                                                _stmt_stack[-1].append(value_221)
                                                value_222 = _Cell(True)
                                                _stmt_stack[-1].append(value_222)
                                                value_223 = fn_t2p_rt_message_clone_ts_readEntries_9770_8c134ce015(state, value_217, value_219, value_221, value_222)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_214()
                                    else:
                                        def value_224():
                                            nonlocal local_t2p_l84_b80febd6a6_171
                                            with _roots.heap.statement_context:
                                                value_225 = local_t2p_l87_b8501ed3b0_209.get()
                                                _stmt_stack[-1].append(value_225)
                                                value_226 = _storage._read_tag_1ace6f09ebc9cd(value_225, _roots.operands[-1])
                                                value_227 = value_226 == 18
                                                if value_227:
                                                    with _roots.heap.statement_context:
                                                        value_228 = local_t2p_l87_b8501ed3b0_209.get()
                                                        _stmt_stack[-1].append(value_228)
                                                        if value_228.tag != 18:
                                                            raise PortableFault(1, None)
                                                        value_229 = value_228.cells[0].get()
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = local_t2p_l85_d19e62c43f_190.get()
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = local_t2p_l70_df915044d4_5.get()
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell(False)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = fn_t2p_rt_message_clone_ts_readEntries_9770_8c134ce015(state, value_230, value_232, value_234, value_235)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l88_53a4f681e3_236 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_238 = local_t2p_l88_53a4f681e3_236
                                                                    value_239 = local_t2p_l85_d19e62c43f_190.get()
                                                                    if value_239 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_240 = value_239.get()
                                                                    value_241 = (value_240._fields[3].get() if value_240._addressed & (1 << 3) else value_240._fields[3])
                                                                    if value_241 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_242 = value_241.get()
                                                                    value_243 = len(value_242.cells)
                                                                    value_244 = int(value_243) & ((1 << 64) - 1)
                                                                    value_245 = float(value_244)
                                                                    value_246 = value_238 < value_245
                                                                    value_247 = value_246
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_247:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_248 = local_t2p_l85_d19e62c43f_190.get()
                                                                            _stmt_stack[-1].append(value_248)
                                                                            if value_248 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_249 = value_248.get()
                                                                            _stmt_stack[-1].append(value_249)
                                                                            value_250 = (value_249._fields[4].get() if value_249._addressed & (1 << 4) else value_249._fields[4])
                                                                            _stmt_stack[-1].append(value_250)
                                                                            if value_250 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_251 = value_250.get()
                                                                            _stmt_stack[-1].append(value_251)
                                                                            value_252 = local_t2p_l88_53a4f681e3_236
                                                                            value_253 = value_252
                                                                            if math.isnan(value_253):
                                                                                value_253 = 0
                                                                            elif math.isinf(value_253):
                                                                                value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                                                                            else:
                                                                                value_253 = int(value_253)
                                                                            value_254 = int(value_253) & ((1 << 64) - 1)
                                                                            if value_254 < 0 or value_254 >= len(value_251.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_255 = value_251.cells[value_254].get()
                                                                            _stmt_stack[-1].append(value_255)
                                                                            value_256 = _Cell(value_255)
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = local_t2p_l70_df915044d4_5.get()
                                                                            _stmt_stack[-1].append(value_257)
                                                                            value_258 = _Cell(value_257)
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb(state, value_256, value_258)
                                                                            _stmt_stack[-1].append(value_259)
                                                                            local_t2p_l89_8ab40717a2_259 = value_259
                                                                            _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_259)
                                                                        with _roots.heap.statement_context:
                                                                            value_261 = local_t2p_l85_d19e62c43f_190.get()
                                                                            _stmt_stack[-1].append(value_261)
                                                                            if value_261 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_262 = value_261.get()
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = (value_262._fields[3].get() if value_262._addressed & (1 << 3) else value_262._fields[3])
                                                                            _stmt_stack[-1].append(value_263)
                                                                            if value_263 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_264 = value_263.get()
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = local_t2p_l88_53a4f681e3_236
                                                                            value_266 = value_265
                                                                            if math.isnan(value_266):
                                                                                value_266 = 0
                                                                            elif math.isinf(value_266):
                                                                                value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                                                                            else:
                                                                                value_266 = int(value_266)
                                                                            value_267 = int(value_266) & ((1 << 64) - 1)
                                                                            if value_267 < 0 or value_267 >= len(value_264.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_268 = value_264.cells[value_267].get()
                                                                            value_269 = _Cell(value_268)
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_269)
                                                                            local_t2p_l90_7eadb0def4_270 = value_270
                                                                        with _roots.heap.statement_context:
                                                                            value_272 = local_t2p_l87_b8501ed3b0_209.get()
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = _storage._read_tag_1ace6f09ebc9cd(value_272, _roots.operands[-1])
                                                                            value_274 = value_273 == 3
                                                                            value_275 = value_274
                                                                            if value_274:
                                                                                value_276 = local_t2p_l90_7eadb0def4_270
                                                                                value_277 = value_276 >= 0.0
                                                                                value_275 = value_277
                                                                            if value_275:
                                                                                with _roots.heap.statement_context:
                                                                                    value_278 = local_t2p_l86_e42fdd540d_197.get()
                                                                                    _stmt_stack[-1].append(value_278)
                                                                                    value_279 = _Cell(value_278)
                                                                                    _stmt_stack[-1].append(value_279)
                                                                                    value_280 = local_t2p_l85_d19e62c43f_190.get()
                                                                                    _stmt_stack[-1].append(value_280)
                                                                                    if value_280 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_281 = value_280.get()
                                                                                    _stmt_stack[-1].append(value_281)
                                                                                    value_282 = (value_281._fields[3].get() if value_281._addressed & (1 << 3) else value_281._fields[3])
                                                                                    _stmt_stack[-1].append(value_282)
                                                                                    if value_282 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_283 = value_282.get()
                                                                                    _stmt_stack[-1].append(value_283)
                                                                                    value_284 = local_t2p_l88_53a4f681e3_236
                                                                                    value_285 = value_284
                                                                                    if math.isnan(value_285):
                                                                                        value_285 = 0
                                                                                    elif math.isinf(value_285):
                                                                                        value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
                                                                                    else:
                                                                                        value_285 = int(value_285)
                                                                                    value_286 = int(value_285) & ((1 << 64) - 1)
                                                                                    if value_286 < 0 or value_286 >= len(value_283.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_287 = value_283.cells[value_286].get()
                                                                                    value_288 = _Cell(value_287)
                                                                                    _stmt_stack[-1].append(value_288)
                                                                                    value_289 = local_t2p_l89_8ab40717a2_259
                                                                                    value_290 = _Cell(value_289)
                                                                                    _stmt_stack[-1].append(value_290)
                                                                                    value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_279, value_288, value_290)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_292 = local_t2p_l86_e42fdd540d_197.get()
                                                                                    _stmt_stack[-1].append(value_292)
                                                                                    if value_292.tag != 7:
                                                                                        raise PortableFault(1, None)
                                                                                    value_293 = value_292._read(0)
                                                                                    _stmt_stack[-1].append(value_293)
                                                                                    value_294 = _Cell(value_293)
                                                                                    _stmt_stack[-1].append(value_294)
                                                                                    value_295 = local_t2p_l85_d19e62c43f_190.get()
                                                                                    _stmt_stack[-1].append(value_295)
                                                                                    if value_295 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_296 = value_295.get()
                                                                                    _stmt_stack[-1].append(value_296)
                                                                                    value_297 = (value_296._fields[3].get() if value_296._addressed & (1 << 3) else value_296._fields[3])
                                                                                    _stmt_stack[-1].append(value_297)
                                                                                    if value_297 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_298 = value_297.get()
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    value_299 = local_t2p_l88_53a4f681e3_236
                                                                                    value_300 = value_299
                                                                                    if math.isnan(value_300):
                                                                                        value_300 = 0
                                                                                    elif math.isinf(value_300):
                                                                                        value_300 = ((1 << 64) - 1) if value_300 > 0 else 0
                                                                                    else:
                                                                                        value_300 = int(value_300)
                                                                                    value_301 = int(value_300) & ((1 << 64) - 1)
                                                                                    if value_301 < 0 or value_301 >= len(value_298.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_302 = value_298.cells[value_301].get()
                                                                                    value_303 = _Cell(value_302)
                                                                                    _stmt_stack[-1].append(value_303)
                                                                                    value_304 = local_t2p_l89_8ab40717a2_259
                                                                                    value_305 = _Cell(value_304)
                                                                                    _stmt_stack[-1].append(value_305)
                                                                                    value_306 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_306)
                                                                                    value_307 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_307)
                                                                                    value_308 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_308)
                                                                                    value_309 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_294, value_303, value_305, value_306, value_307, value_308)
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_310 = local_t2p_l88_53a4f681e3_236
                                                                        value_311 = value_310 + 1.0
                                                                        local_t2p_l88_53a4f681e3_236 = value_311
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                        value_224()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_312 = local_t2p_l84_b80febd6a6_171
                                value_313 = value_312 + 1.0
                                local_t2p_l84_b80febd6a6_171 = value_313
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
                value_314 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_314)
                if value_314 is None:
                    raise PortableFault(1, None)
                value_315 = value_314.get()
                _stmt_stack[-1].append(value_315)
                value_316 = (value_315._fields[0].get() if value_315._addressed & (1 << 0) else value_315._fields[0])
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = local_t2p_l70_df915044d4_5.get()
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = fn_t2p_rt_message_clone_ts_readValue_9237___237b3ed4fb(state, value_317, value_319)
                _stmt_stack[-1].append(value_320)
                _roots.operands[0].append(value_320)
                return value_320
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b = False
def fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b(state):
    "Generated function: fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b"
    global _linked_fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b, unit_7b3fe7ddb961, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_message_clone_ts_mapPrototype_883_297aa1984b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsMapClass_309365____7b6d7299ba(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2, value_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912 = False
def fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912(state):
    "Generated function: fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912"
    global _linked_fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_message_clone_ts_setPrototype_889_94afce0912 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2, value_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e = False
def fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_b9a240d13e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36 = False
def fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_d195258f36 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_jsWeakSetClass_302017____78deb84c21(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d = False
def fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_77b5c8f14d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_47f60a2a99.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2, value_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338 = False
def fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_0e8cd64338 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_7b92f80709.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2, value_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e = False
def fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e(state):
    "Generated function: fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e"
    global _linked_fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_message_clone_ts_baseToString_916_ddf2fc855e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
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
            return None
        except _Return as returned:
            return returned.value
