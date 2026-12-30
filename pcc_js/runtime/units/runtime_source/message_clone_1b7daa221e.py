# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f73346137333464363537333733363136373635346536663634363535663331333033343332"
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

class Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f733461373334643635373337333631363736353533366536313730373336383666373435663331333133373331"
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

class Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f733461373334643635373337333631363736353537373236393734363535323635373337353663373435663331333433393334"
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

class Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f7335373732363937343635373235663331333533383339"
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

class Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f73346137333464363537333733363136373635353636313663373536353566333633353338"
    __slots__ = ()
Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(0, ())
Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_1 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(1, ())

def fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, local_t2p_l8068_29b023d853_0, local_t2p_l8069_2f1479a298_1):
    "Generated function: fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e"
    with state._heap.frame(state, (local_t2p_l8068_29b023d853_0, local_t2p_l8069_2f1479a298_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l8068_29b023d853_0.get()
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
                    value_10 = local_t2p_l8068_29b023d853_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l8069_2f1479a298_1.get()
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
                value_15 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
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

def fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, local_t2p_l8070_12d4173156_0, local_t2p_l8071_61e1548551_1) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab"
    with state._heap.frame(state, (local_t2p_l8070_12d4173156_0, local_t2p_l8071_61e1548551_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l8072_0e3f3c9672_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l8072_0e3f3c9672_2
                            value_5 = local_t2p_l8070_12d4173156_0.get()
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
                                    value_14 = local_t2p_l8070_12d4173156_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l8072_0e3f3c9672_2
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
                                    local_t2p_l8073_c3021dadfc_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l8073_c3021dadfc_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l8073_c3021dadfc_21
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                                    value_27 = value_26 == 4
                                    value_28 = value_27
                                    if value_27:
                                        value_29 = local_t2p_l8073_c3021dadfc_21
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 4:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        value_33 = local_t2p_l8071_61e1548551_1.get()
                                        value_34 = value_32 == value_33
                                        value_28 = value_34
                                    if value_28:
                                        def value_35():
                                            nonlocal local_t2p_l8072_0e3f3c9672_2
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
                                value_36 = local_t2p_l8072_0e3f3c9672_2
                                value_37 = value_36 + 1.0
                                local_t2p_l8072_0e3f3c9672_2 = value_37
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

_linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac = False
def fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, local_t2p_l8074_9871ddf8ed_0, local_t2p_l8075_ad8a26d0ae_1, local_t2p_l8076_ac7d44243c_2) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac"
    global _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac = True
    with state._heap.frame(state, (local_t2p_l8074_9871ddf8ed_0, local_t2p_l8075_ad8a26d0ae_1, local_t2p_l8076_ac7d44243c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l8077_e43a3677b4_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l8077_e43a3677b4_3
                            value_6 = local_t2p_l8074_9871ddf8ed_0.get()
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
                                    value_15 = local_t2p_l8074_9871ddf8ed_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l8077_e43a3677b4_3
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
                                    local_t2p_l8078_b1caf3b4be_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l8078_b1caf3b4be_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                                    value_28 = value_27 == 4
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l8078_b1caf3b4be_22.get()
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
                                        value_34 = local_t2p_l8075_ad8a26d0ae_1.get()
                                        value_35 = value_33 == value_34
                                        value_29 = value_35
                                    if value_29:
                                        def value_36():
                                            nonlocal local_t2p_l8077_e43a3677b4_3
                                            with _roots.heap.statement_context:
                                                value_37 = local_t2p_l8078_b1caf3b4be_22.get()
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                                value_40 = not (value_39)
                                                value_41 = value_40
                                                if value_40:
                                                    value_42 = local_t2p_l8078_b1caf3b4be_22.get()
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
                                                    value_47 = local_t2p_l8078_b1caf3b4be_22.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l8076_ac7d44243c_2.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_51, value_54)
                                                    value_46 = value_55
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
                                value_56 = local_t2p_l8077_e43a3677b4_3
                                value_57 = value_56 + 1.0
                                local_t2p_l8077_e43a3677b4_3 = value_57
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

_linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a = False
def fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, local_t2p_l8079_225acbde76_0, local_t2p_l8080_24722d97e5_1, local_t2p_l8081_241b37559f_2, local_t2p_l8082_a618616cd7_3, local_t2p_l8083_cb4dca2e9b_4):
    "Generated function: fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a"
    global _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a = True
    with state._heap.frame(state, (local_t2p_l8079_225acbde76_0, local_t2p_l8080_24722d97e5_1, local_t2p_l8081_241b37559f_2, local_t2p_l8082_a618616cd7_3, local_t2p_l8083_cb4dca2e9b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l8084_faf0db90e5_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8081_241b37559f_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l8080_24722d97e5_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l8081_241b37559f_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_13, value_16)
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l8081_241b37559f_2.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_27)
                            value_18 = value_28
                        value_29 = value_18
                        if value_18:
                            value_30 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = value_32.tag
                            value_34 = value_33 == 1
                            value_29 = value_34
                        value_35 = value_29
                        if value_29:
                            value_36 = local_t2p_l8080_24722d97e5_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("constructor")
                            _stmt_stack[-1].append(value_38)
                            value_39 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_37, value_38)
                            value_40 = not (value_39)
                            value_35 = value_40
                        value_41 = value_35
                        if value_35:
                            value_42 = local_t2p_l8080_24722d97e5_1.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("toString")
                            _stmt_stack[-1].append(value_44)
                            value_45 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_43, value_44)
                            value_46 = not (value_45)
                            value_41 = value_46
                        value_47 = value_41
                        if value_41:
                            value_48 = local_t2p_l8081_241b37559f_2.get()
                            _stmt_stack[-1].append(value_48)
                            if value_48.tag != 7:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("toString")
                            _stmt_stack[-1].append(value_51)
                            value_52 = fn_t2p_rt_message_clone_ts_hasLocal_2185____1a7dd5f5ab(state, value_50, value_51)
                            value_53 = not (value_52)
                            value_47 = value_53
                        value_54 = value_47
                        if value_47:
                            value_55 = local_t2p_l8081_241b37559f_2.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55.tag != 7:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("constructor")
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l8082_a618616cd7_3.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, value_57, value_58, value_61)
                            value_54 = value_62
                        value_63 = value_54
                        if value_54:
                            value_64 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("toString")
                            _stmt_stack[-1].append(value_66)
                            value_67 = state.global_t2p_rt_message_clone_ts_baseToString_917_98aa3e5e4a.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = fn_t2p_rt_message_clone_ts_unchangedData_24_1ae5c74dac(state, value_65, value_66, value_69)
                            value_63 = value_70
                        local_t2p_l8084_faf0db90e5_5 = value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l8084_faf0db90e5_5
                value_72 = not (value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("t2p: message clone diagnostics need the original native prototype profile")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_73)
                        _stmt_stack[-1].append(value_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
                        _roots.operands[0].append(value_75)
                        return value_75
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
                value_76 = local_t2p_l8079_225acbde76_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8083_cb4dca2e9b_4.get()
                value_79 = "#<" + value_78
                value_80 = value_79 + ">"
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_77, value_81)
                _stmt_stack[-1].append(value_82)
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309 = False
def fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, local_t2p_l8085_8d279ac1e8_0, local_t2p_l8086_706fb9d782_1, local_t2p_l8087_85de5c1a13_2, local_t2p_l8088_5441bc94c8_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_properties_3782__47ac141309"
    global _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_message_clone_ts_properties_3782__47ac141309 = True
    with state._heap.frame(state, (local_t2p_l8085_8d279ac1e8_0, local_t2p_l8086_706fb9d782_1, local_t2p_l8087_85de5c1a13_2, local_t2p_l8088_5441bc94c8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8086_706fb9d782_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l8089_003a3fe9a7_8 = value_8
                _roots.scopes[-1].append(local_t2p_l8089_003a3fe9a7_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l8090_4fbfaffebe_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l8090_4fbfaffebe_9
                            value_12 = local_t2p_l8089_003a3fe9a7_8
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                            if value_17:
                                value_19 = local_t2p_l8085_8d279ac1e8_0.get()
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                                value_22 = not (value_21)
                                value_18 = value_22
                            value_23 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            try:
                                value_24 = local_t2p_l8089_003a3fe9a7_8
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l8090_4fbfaffebe_9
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
                                local_t2p_l8091_2042a139ea_29 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l8088_5441bc94c8_3.get()
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l8091_2042a139ea_29
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_34)
                                    value_36 = value_35 < 0.0
                                    value_32 = value_36
                                value_37 = value_32
                                if value_32:
                                    value_38 = local_t2p_l8086_706fb9d782_1.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l8091_2042a139ea_29
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_40, value_42)
                                    value_37 = value_43
                                if value_37:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_44 = local_t2p_l8086_706fb9d782_1.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l8091_2042a139ea_29
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l8092_b41a597ed0_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l8092_b41a597ed0_49)
                                        with _roots.heap.statement_context:
                                            value_51 = local_t2p_l8087_85de5c1a13_2.get()
                                            _stmt_stack[-1].append(value_51)
                                            if value_51 is None:
                                                raise PortableFault(1, None)
                                            value_52 = value_51.get()
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                            _stmt_stack[-1].append(value_53)
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l8091_2042a139ea_29
                                            value_56 = value_54.capacity
                                            try:
                                                value_54.cells.append(_Cell(value_55))
                                                value_57 = len(value_54.cells)
                                                value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                if value_54.capacity != value_56:
                                                    value_54.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        with _roots.heap.statement_context:
                                            value_58 = local_t2p_l8087_85de5c1a13_2.get()
                                            _stmt_stack[-1].append(value_58)
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                                            _stmt_stack[-1].append(value_60)
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = local_t2p_l8085_8d279ac1e8_0.get()
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = local_t2p_l8092_b41a597ed0_49
                                            value_65 = _storage._copy_722c8d56560652(value_64, False)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_63, value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = value_61.capacity
                                            try:
                                                value_61.cells.append(_Cell(value_67))
                                                value_69 = len(value_61.cells)
                                                value_61.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                                if value_61.capacity != value_68:
                                                    value_61.owner = object()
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
                                value_70 = local_t2p_l8090_4fbfaffebe_9
                                value_71 = value_70 + 1.0
                                local_t2p_l8090_4fbfaffebe_9 = value_71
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

def fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, local_t2p_l8093_ca107e7dd0_0, local_t2p_l8094_10949e45de_1, local_t2p_l8095_94cb069e31_2, local_t2p_l8096_45cc366f12_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f"
    with state._heap.frame(state, (local_t2p_l8093_ca107e7dd0_0, local_t2p_l8094_10949e45de_1, local_t2p_l8095_94cb069e31_2, local_t2p_l8096_45cc366f12_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l8097_c4575fa6f0_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l8097_c4575fa6f0_5)
                    value_8 = value_7
                local_t2p_l8098_68aabac2c5_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l8099_2b9bded47b_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l8099_2b9bded47b_9
                            value_12 = local_t2p_l8094_10949e45de_1.get()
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
                                value_21 = local_t2p_l8094_10949e45de_1.get()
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
                                value_25 = local_t2p_l8099_2b9bded47b_9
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
                                        value_29 = local_t2p_l8098_68aabac2c5_8.get()
                                        _stmt_stack[-1].append(value_29)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l8094_10949e45de_1.get()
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
                                        value_35 = local_t2p_l8099_2b9bded47b_9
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
                                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = value_30.capacity
                                        try:
                                            value_30.cells.append(_Cell(value_39))
                                            value_41 = len(value_30.cells)
                                            value_30.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_30.capacity != value_40:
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
                                        value_42 = local_t2p_l8096_45cc366f12_3.get()
                                        if value_42:
                                            def value_43():
                                                nonlocal local_t2p_l8099_2b9bded47b_9
                                                with _roots.heap.statement_context:
                                                    value_44 = local_t2p_l8098_68aabac2c5_8.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    if value_44 is None:
                                                        raise PortableFault(1, None)
                                                    value_45 = value_44.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l8094_10949e45de_1.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    if value_46 is None:
                                                        raise PortableFault(1, None)
                                                    value_47 = value_46.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                                    _stmt_stack[-1].append(value_48)
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l8099_2b9bded47b_9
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
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = value_45.capacity
                                                    try:
                                                        value_45.cells.append(_Cell(value_54))
                                                        value_56 = len(value_45.cells)
                                                        value_45.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                                        if value_45.capacity != value_55:
                                                            value_45.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_43()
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
                                value_57 = local_t2p_l8099_2b9bded47b_9
                                value_58 = value_57 + 1.0
                                local_t2p_l8099_2b9bded47b_9 = value_58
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
                    local_t2p_l8100_d91bc0c403_58 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_60 = local_t2p_l8100_d91bc0c403_58
                            value_61 = local_t2p_l8098_68aabac2c5_8.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = len(value_62.cells)
                            value_64 = int(value_63) & ((1 << 64) - 1)
                            value_65 = float(value_64)
                            value_66 = value_60 < value_65
                            value_67 = value_66
                            if value_66:
                                value_68 = local_t2p_l8093_ca107e7dd0_0.get()
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                                value_71 = not (value_70)
                                value_67 = value_71
                            value_72 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_72:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l8095_94cb069e31_2.get()
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                                _stmt_stack[-1].append(value_75)
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l8093_ca107e7dd0_0.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l8098_68aabac2c5_8.get()
                                _stmt_stack[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l8100_d91bc0c403_58
                                value_82 = value_81
                                if math.isnan(value_82):
                                    value_82 = 0
                                elif math.isinf(value_82):
                                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                else:
                                    value_82 = int(value_82)
                                value_83 = int(value_82) & ((1 << 64) - 1)
                                if value_83 < 0 or value_83 >= len(value_80.cells):
                                    raise PortableFault(1, None)
                                value_84 = value_80.cells[value_83].get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _storage._copy_722c8d56560652(value_84, False)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_78, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = value_76.capacity
                                try:
                                    value_76.cells.append(_Cell(value_87))
                                    value_89 = len(value_76.cells)
                                    value_76.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                                    if value_76.capacity != value_88:
                                        value_76.owner = object()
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
                                value_90 = local_t2p_l8100_d91bc0c403_58
                                value_91 = value_90 + 1.0
                                local_t2p_l8100_d91bc0c403_58 = value_91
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

_linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2 = False
def fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, local_t2p_l8101_ec8d4b30dd_0, local_t2p_l8102_84edcfc95d_1):
    "Generated function: fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2"
    global _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2 = True
    with state._heap.frame(state, (local_t2p_l8101_ec8d4b30dd_0, local_t2p_l8102_84edcfc95d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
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
                value_7 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 1
                if value_9:
                    try:
                        value_10 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_1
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
                value_11 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 == 2
                if value_13:
                    try:
                        value_14 = local_t2p_l8102_84edcfc95d_1.get()
                        if value_14.tag != 2:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15
                        value_17 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(2, (value_16,))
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
                value_18 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 == 3
                if value_20:
                    try:
                        value_21 = local_t2p_l8102_84edcfc95d_1.get()
                        if value_21.tag != 3:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = value_22
                        value_24 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(3, (value_23,))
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
                value_25 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 5
                if value_27:
                    try:
                        value_28 = local_t2p_l8102_84edcfc95d_1.get()
                        if value_28.tag != 5:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = value_29
                        value_31 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(5, (value_30,))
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
                value_32 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._read_tag_722c8d56560652(value_32, _roots.operands[-1])
                value_34 = value_33 == 4
                if value_34:
                    try:
                        value_35 = local_t2p_l8102_84edcfc95d_1.get()
                        if value_35.tag != 4:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        value_37 = value_36
                        value_38 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(4, (value_37,))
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
                value_39 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 == 6
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l8102_84edcfc95d_1.get()
                        _stmt_stack[-1].append(value_42)
                        if value_42.tag != 6:
                            raise PortableFault(1, None)
                        value_43 = value_42._read(0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_44)
                        local_t2p_l8103_aaef642f1c_45 = value_45
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l8103_aaef642f1c_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_48)
                        value_50 = value_49 > 100.0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = _Cell("t2p: long Symbol clone diagnostics need native truncation")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_51)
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
                                value_53 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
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
                        value_54 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8103_aaef642f1c_45
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_55, value_57)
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
                value_59 = local_t2p_l8102_84edcfc95d_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _storage._read_tag_722c8d56560652(value_59, _roots.operands[-1])
                value_61 = value_60 == 8
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("t2p: cloning a BigInt message value is not translated yet")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_62)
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
                        value_64 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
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
                value_65 = local_t2p_l8102_84edcfc95d_1.get()
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = value_65._read(0)
                local_t2p_l8104_fe5c5e87eb_66 = value_66
                _roots.scopes[-1].append(local_t2p_l8104_fe5c5e87eb_66)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l8104_fe5c5e87eb_66
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[10].get() if value_69._addressed & (1 << 10) else value_69._fields[10])
                if value_70:
                    try:
                        value_71 = None
                        try:
                            value_73 = local_t2p_l8101_ec8d4b30dd_0.get()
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
                            value_78 = local_t2p_l8101_ec8d4b30dd_0.get()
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
                        value_81 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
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
                value_82 = local_t2p_l8101_ec8d4b30dd_0.get()
                _stmt_stack[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l8104_fe5c5e87eb_66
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
                local_t2p_l8105_e794fc8ffb_89 = value_89
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l8105_e794fc8ffb_89
                value_92 = value_91 >= 0.0
                if value_92:
                    try:
                        value_93 = local_t2p_l8105_e794fc8ffb_89
                        value_94 = value_93
                        value_95 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, (value_94,))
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
                value_96 = local_t2p_l8104_fe5c5e87eb_66
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                value_99 = _storage._copy_bd2038ed2e069f(value_98, False)
                local_t2p_l8106_2e00f4ab51_99 = _roots.bind(_Cell(value_99))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _storage._read_tag_bd2038ed2e069f(value_101, _roots.operands[-1])
                value_103 = value_102 == 19
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l8104_fe5c5e87eb_66
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = state.global_t2p_rt_message_clone_ts_weakMapPrototype_4f1e1afbd2.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _storage._copy_722c8d56560652(value_108, False)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _storage._copy_722c8d56560652(value_111, False)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("WeakMap")
                        _stmt_stack[-1].append(value_114)
                        value_115 = fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, value_105, value_107, value_110, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        _roots.operands[0].append(value_115)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _storage._read_tag_bd2038ed2e069f(value_116, _roots.operands[-1])
                value_118 = value_117 == 20
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l8104_fe5c5e87eb_66
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = state.global_t2p_rt_message_clone_ts_weakSetPrototype_083d7cdcfb.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _storage._copy_722c8d56560652(value_123, False)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _storage._copy_722c8d56560652(value_126, False)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("WeakSet")
                        _stmt_stack[-1].append(value_129)
                        value_130 = fn_t2p_rt_message_clone_ts_weakRejection_27_c3ee2ffb6a(state, value_120, value_122, value_125, value_128, value_129)
                        _stmt_stack[-1].append(value_130)
                        _roots.operands[0].append(value_130)
                        return value_130
                    except (_Return, _Thrown) as _stmt_error:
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
                value_131 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _storage._read_tag_bd2038ed2e069f(value_131, _roots.operands[-1])
                value_133 = value_132 == 5
                value_134 = value_133
                if value_133:
                    value_135 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_135)
                    if value_135.tag != 5:
                        raise PortableFault(1, None)
                    value_136 = value_135._read(3)
                    value_137 = value_136 != ""
                    value_134 = value_137
                value_138 = value_134
                if value_134:
                    value_139 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_139)
                    if value_139.tag != 5:
                        raise PortableFault(1, None)
                    value_140 = value_139._read(3)
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_141)
                    value_143 = value_142 <= 100.0
                    value_138 = value_143
                if value_138:
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = local_t2p_l8106_2e00f4ab51_99.get()
                        _stmt_stack[-1].append(value_146)
                        if value_146.tag != 5:
                            raise PortableFault(1, None)
                        value_147 = value_146._read(3)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_145, value_148)
                        _stmt_stack[-1].append(value_149)
                        _roots.operands[0].append(value_149)
                        return value_149
                    except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _storage._read_tag_bd2038ed2e069f(value_150, _roots.operands[-1])
                value_152 = value_151 == 21
                value_153 = value_152
                if value_152:
                    value_154 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_154)
                    if value_154.tag != 21:
                        raise PortableFault(1, None)
                    value_155 = value_154._read(0)
                    _stmt_stack[-1].append(value_155)
                    value_156 = _storage._read_tag_722c8d56560652(value_155, _roots.operands[-1])
                    value_157 = value_156 == 6
                    value_153 = value_157
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("[object Symbol]")
                        _stmt_stack[-1].append(value_160)
                        value_161 = fn_t2p_rt_message_clone_ts_reject_2014____96de07f33e(state, value_159, value_160)
                        _stmt_stack[-1].append(value_161)
                        _roots.operands[0].append(value_161)
                        return value_161
                    except (_Return, _Thrown) as _stmt_error:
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
                value_162 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _storage._read_tag_bd2038ed2e069f(value_162, _roots.operands[-1])
                value_164 = value_163 != 0
                value_165 = value_164
                if value_164:
                    value_166 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_166)
                    value_167 = _storage._read_tag_bd2038ed2e069f(value_166, _roots.operands[-1])
                    value_168 = value_167 != 3
                    value_165 = value_168
                value_169 = value_165
                if value_165:
                    value_170 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_170)
                    value_171 = _storage._read_tag_bd2038ed2e069f(value_170, _roots.operands[-1])
                    value_172 = value_171 != 17
                    value_169 = value_172
                value_173 = value_169
                if value_169:
                    value_174 = local_t2p_l8106_2e00f4ab51_99.get()
                    _stmt_stack[-1].append(value_174)
                    value_175 = _storage._read_tag_bd2038ed2e069f(value_174, _roots.operands[-1])
                    value_176 = value_175 != 18
                    value_173 = value_176
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_177 = _Cell("t2p: message cloning needs an independently admitted object serialization protocol")
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_177)
                        _stmt_stack[-1].append(value_178)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
                        _roots.operands[0].append(value_179)
                        return value_179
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
                value_180 = local_t2p_l8101_ec8d4b30dd_0.get()
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180.get()
                value_182 = (value_181._fields[2].get() if value_181._addressed & (1 << 2) else value_181._fields[2])
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                value_184 = len(value_183.cells)
                value_185 = int(value_184) & ((1 << 64) - 1)
                value_186 = float(value_185)
                local_t2p_l8107_3c2f4f19d0_186 = value_186
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l8108_696df4668b_187 = "ordinary"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_189 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _storage._read_tag_bd2038ed2e069f(value_189, _roots.operands[-1])
                value_191 = value_190 == 3
                if value_191:
                    try:
                        local_t2p_l8108_696df4668b_187 = "array"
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
                value_192 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _storage._read_tag_bd2038ed2e069f(value_192, _roots.operands[-1])
                value_194 = value_193 == 17
                if value_194:
                    try:
                        local_t2p_l8108_696df4668b_187 = "map"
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
                value_195 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _storage._read_tag_bd2038ed2e069f(value_195, _roots.operands[-1])
                value_197 = value_196 == 18
                if value_197:
                    try:
                        local_t2p_l8108_696df4668b_187 = "set"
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
                        value_198 = local_t2p_l8108_696df4668b_187
                        with _roots.heap.scope_context:
                            try:
                                value_199 = _Vector([], 0)
                                local_t2p_l8109_bd923cf01f_199 = _roots.bind(_Cell(value_199))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_201 = _roots.keep(local_t2p_l8109_bd923cf01f_199)
                            value_202 = value_201
                        with _roots.heap.scope_context:
                            try:
                                value_203 = _Vector([], 0)
                                local_t2p_l8110_6a08bcba4a_203 = _roots.bind(_Cell(value_203))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_205 = _roots.keep(local_t2p_l8110_6a08bcba4a_203)
                            value_206 = value_205
                        value_207 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(value_198, 0.0, False, value_202, value_206))
                        local_t2p_l8111_573d3b88f9_207 = _roots.bind(_Cell(value_207))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_209 = _roots.keep(local_t2p_l8111_573d3b88f9_207)
                    value_210 = value_209
                local_t2p_l8112_faa877ff70_210 = _roots.bind(_Cell(value_210))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l8101_ec8d4b30dd_0.get()
                _stmt_stack[-1].append(value_212)
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212.get()
                _stmt_stack[-1].append(value_213)
                value_214 = (value_213._fields[2].get() if value_213._addressed & (1 << 2) else value_213._fields[2])
                _stmt_stack[-1].append(value_214)
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214.get()
                _stmt_stack[-1].append(value_215)
                value_216 = local_t2p_l8112_faa877ff70_210.get()
                _stmt_stack[-1].append(value_216)
                value_217 = value_215.capacity
                try:
                    value_215.cells.append(_Cell(value_216))
                    value_218 = len(value_215.cells)
                    value_215.capacity = value_217 if value_218 <= value_217 else max(value_218, max(1, value_217 * 2))
                    if value_215.capacity != value_217:
                        value_215.owner = object()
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
                value_219 = local_t2p_l8101_ec8d4b30dd_0.get()
                _stmt_stack[-1].append(value_219)
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                _stmt_stack[-1].append(value_220)
                value_221 = (value_220._fields[1].get() if value_220._addressed & (1 << 1) else value_220._fields[1])
                _stmt_stack[-1].append(value_221)
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221.get()
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l8104_fe5c5e87eb_66
                value_224 = value_222.capacity
                try:
                    value_222.cells.append(_Cell(value_223))
                    value_225 = len(value_222.cells)
                    value_222.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                    if value_222.capacity != value_224:
                        value_222.owner = object()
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
                value_226 = local_t2p_l8101_ec8d4b30dd_0.get()
                _stmt_stack[-1].append(value_226)
                if value_226 is None:
                    raise PortableFault(1, None)
                value_227 = value_226.get()
                _stmt_stack[-1].append(value_227)
                value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                _stmt_stack[-1].append(value_228)
                value_229 = local_t2p_l8104_fe5c5e87eb_66
                value_230 = local_t2p_l8107_3c2f4f19d0_186
                if not isinstance(value_228, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_228.check(state._heap, value_229, 1, "t2p: invalid weak-table handle")
                value_228.set_entry(value_229, value_230)
            except (_Return, _Thrown) as _stmt_error:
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
                value_231 = local_t2p_l8106_2e00f4ab51_99.get()
                _stmt_stack[-1].append(value_231)
                value_232 = _storage._read_tag_bd2038ed2e069f(value_231, _roots.operands[-1])
                value_233 = value_232 == 0
                if value_233:
                    _stmt_stack.append([])
                    try:
                        value_234 = local_t2p_l8101_ec8d4b30dd_0.get()
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = local_t2p_l8102_84edcfc95d_1.get()
                        _stmt_stack[-1].append(value_236)
                        value_237 = _storage._copy_722c8d56560652(value_236, False)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = local_t2p_l8112_faa877ff70_210.get()
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(True)
                        _stmt_stack[-1].append(value_241)
                        value_242 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_235, value_238, value_240, value_241)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_243 = local_t2p_l8106_2e00f4ab51_99.get()
                        _stmt_stack[-1].append(value_243)
                        value_244 = _storage._read_tag_bd2038ed2e069f(value_243, _roots.operands[-1])
                        value_245 = value_244 == 3
                        if value_245:
                            try:
                                value_246 = None
                                try:
                                    value_248 = local_t2p_l8112_faa877ff70_210.get()
                                    if value_248 is None:
                                        raise PortableFault(1, None)
                                    value_249 = value_248.get()
                                    value_247 = value_249
                                except PortableFault as value_250:
                                    value_246 = value_250
                                    value_247 = None
                                value_251 = local_t2p_l8106_2e00f4ab51_99.get()
                                if value_251.tag != 3:
                                    raise PortableFault(1, None)
                                value_252 = value_251._read(2)
                                if value_252 is None:
                                    raise PortableFault(1, None)
                                value_253 = value_252.get()
                                value_254 = (value_253._fields[0].get() if value_253._addressed & (1 << 0) else value_253._fields[0])
                                if value_246 is not None:
                                    raise value_246
                                value_247._cell(1).value = value_254
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_255 = None
                                try:
                                    value_257 = local_t2p_l8112_faa877ff70_210.get()
                                    if value_257 is None:
                                        raise PortableFault(1, None)
                                    value_258 = value_257.get()
                                    value_256 = value_258
                                except PortableFault as value_259:
                                    value_255 = value_259
                                    value_256 = None
                                value_260 = local_t2p_l8106_2e00f4ab51_99.get()
                                if value_260.tag != 3:
                                    raise PortableFault(1, None)
                                value_261 = value_260._read(2)
                                if value_261 is None:
                                    raise PortableFault(1, None)
                                value_262 = value_261.get()
                                value_263 = (value_262._fields[1].get() if value_262._addressed & (1 << 1) else value_262._fields[1])
                                if value_255 is not None:
                                    raise value_255
                                value_256._cell(2).value = value_263
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_264 = local_t2p_l8112_faa877ff70_210.get()
                                _stmt_stack[-1].append(value_264)
                                if value_264 is None:
                                    raise PortableFault(1, None)
                                value_265 = value_264.get()
                                _stmt_stack[-1].append(value_265)
                                value_266 = (value_265._fields[2].get() if value_265._addressed & (1 << 2) else value_265._fields[2])
                                if value_266:
                                    with _roots.heap.statement_context:
                                        def value_267():
                                            nonlocal local_t2p_l8105_e794fc8ffb_89, local_t2p_l8107_3c2f4f19d0_186, local_t2p_l8108_696df4668b_187
                                            try:
                                                local_t2p_l8113_cbf84c01b8_267 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_269 = local_t2p_l8113_cbf84c01b8_267
                                                        value_270 = local_t2p_l8112_faa877ff70_210.get()
                                                        if value_270 is None:
                                                            raise PortableFault(1, None)
                                                        value_271 = value_270.get()
                                                        value_272 = (value_271._fields[1].get() if value_271._addressed & (1 << 1) else value_271._fields[1])
                                                        value_273 = value_269 < value_272
                                                        value_274 = value_273
                                                        if value_273:
                                                            value_275 = local_t2p_l8101_ec8d4b30dd_0.get()
                                                            if value_275 is None:
                                                                raise PortableFault(1, None)
                                                            value_276 = value_275.get()
                                                            value_277 = (value_276._fields[3].get() if value_276._addressed & (1 << 3) else value_276._fields[3])
                                                            value_278 = not (value_277)
                                                            value_274 = value_278
                                                        value_279 = value_274
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_279:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_280 = local_t2p_l8113_cbf84c01b8_267
                                                            value_281 = local_t2p_l8106_2e00f4ab51_99.get()
                                                            _stmt_stack[-1].append(value_281)
                                                            if value_281.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_282 = value_281._read(0)
                                                            _stmt_stack[-1].append(value_282)
                                                            if value_282 is None:
                                                                raise PortableFault(1, None)
                                                            value_283 = value_282.get()
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = len(value_283.cells)
                                                            value_285 = int(value_284) & ((1 << 64) - 1)
                                                            value_286 = float(value_285)
                                                            value_287 = value_280 < value_286
                                                            value_288 = value_287
                                                            if value_287:
                                                                value_289 = local_t2p_l8106_2e00f4ab51_99.get()
                                                                _stmt_stack[-1].append(value_289)
                                                                if value_289.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_290 = value_289._read(1)
                                                                _stmt_stack[-1].append(value_290)
                                                                if value_290 is None:
                                                                    raise PortableFault(1, None)
                                                                value_291 = value_290.get()
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = local_t2p_l8113_cbf84c01b8_267
                                                                value_293 = value_292
                                                                if math.isnan(value_293):
                                                                    value_293 = 0
                                                                elif math.isinf(value_293):
                                                                    value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
                                                                else:
                                                                    value_293 = int(value_293)
                                                                value_294 = int(value_293) & ((1 << 64) - 1)
                                                                if value_294 < 0 or value_294 >= len(value_291.cells):
                                                                    raise PortableFault(1, None)
                                                                value_295 = value_291.cells[value_294].get()
                                                                value_288 = value_295
                                                            if value_288:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_296 = local_t2p_l8106_2e00f4ab51_99.get()
                                                                        if value_296.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_297 = value_296._read(0)
                                                                        if value_297 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_298 = value_297.get()
                                                                        value_299 = local_t2p_l8113_cbf84c01b8_267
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
                                                                        value_303 = _storage._copy_722c8d56560652(value_302, False)
                                                                        local_t2p_l8114_ac99f83a7e_303 = value_303
                                                                        _roots.scopes[-1].append(local_t2p_l8114_ac99f83a7e_303)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_305 = local_t2p_l8112_faa877ff70_210.get()
                                                                        _stmt_stack[-1].append(value_305)
                                                                        if value_305 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_306 = value_305.get()
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = (value_306._fields[3].get() if value_306._addressed & (1 << 3) else value_306._fields[3])
                                                                        _stmt_stack[-1].append(value_307)
                                                                        if value_307 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_308 = value_307.get()
                                                                        _stmt_stack[-1].append(value_308)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_309 = local_t2p_l8113_cbf84c01b8_267
                                                                                local_t2p_l8115_73c5487922_309 = value_309
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_311 = local_t2p_l8115_73c5487922_309
                                                                            value_312 = value_311 == 0.0
                                                                            if value_312:
                                                                                value_313 = "0"
                                                                            else:
                                                                                value_314 = local_t2p_l8115_73c5487922_309
                                                                                value_315 = _roots.keep(_t2p_float_text(value_314, 64, "Decimal"))
                                                                                value_313 = value_315
                                                                            value_316 = _roots.keep(value_313)
                                                                        value_317 = "" + value_316
                                                                        value_318 = value_308.capacity
                                                                        try:
                                                                            value_308.cells.append(_Cell(value_317))
                                                                            value_319 = len(value_308.cells)
                                                                            value_308.capacity = value_318 if value_319 <= value_318 else max(value_319, max(1, value_318 * 2))
                                                                            if value_308.capacity != value_318:
                                                                                value_308.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                    with _roots.heap.statement_context:
                                                                        value_320 = local_t2p_l8112_faa877ff70_210.get()
                                                                        _stmt_stack[-1].append(value_320)
                                                                        if value_320 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_321 = value_320.get()
                                                                        _stmt_stack[-1].append(value_321)
                                                                        value_322 = (value_321._fields[4].get() if value_321._addressed & (1 << 4) else value_321._fields[4])
                                                                        _stmt_stack[-1].append(value_322)
                                                                        if value_322 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_323 = value_322.get()
                                                                        _stmt_stack[-1].append(value_323)
                                                                        value_324 = local_t2p_l8101_ec8d4b30dd_0.get()
                                                                        _stmt_stack[-1].append(value_324)
                                                                        value_325 = _Cell(value_324)
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = local_t2p_l8114_ac99f83a7e_303
                                                                        value_327 = _storage._copy_722c8d56560652(value_326, False)
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = _Cell(value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_325, value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = value_323.capacity
                                                                        try:
                                                                            value_323.cells.append(_Cell(value_329))
                                                                            value_331 = len(value_323.cells)
                                                                            value_323.capacity = value_330 if value_331 <= value_330 else max(value_331, max(1, value_330 * 2))
                                                                            if value_323.capacity != value_330:
                                                                                value_323.owner = object()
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
                                                            value_332 = local_t2p_l8113_cbf84c01b8_267
                                                            value_333 = value_332 + 1.0
                                                            local_t2p_l8113_cbf84c01b8_267 = value_333
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_267()
                                    _stmt_stack.append([])
                                    try:
                                        value_334 = local_t2p_l8101_ec8d4b30dd_0.get()
                                        _stmt_stack[-1].append(value_334)
                                        if value_334 is None:
                                            raise PortableFault(1, None)
                                        value_335 = value_334.get()
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = (value_335._fields[3].get() if value_335._addressed & (1 << 3) else value_335._fields[3])
                                        value_337 = not (value_336)
                                        if value_337:
                                            def value_338():
                                                nonlocal local_t2p_l8105_e794fc8ffb_89, local_t2p_l8107_3c2f4f19d0_186, local_t2p_l8108_696df4668b_187
                                                _stmt_stack.append([])
                                                try:
                                                    value_339 = local_t2p_l8101_ec8d4b30dd_0.get()
                                                    _stmt_stack[-1].append(value_339)
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = local_t2p_l8102_84edcfc95d_1.get()
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = _storage._copy_722c8d56560652(value_341, False)
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _Cell(value_342)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = local_t2p_l8112_faa877ff70_210.get()
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = _Cell(value_344)
                                                    _stmt_stack[-1].append(value_345)
                                                    value_346 = _Cell(False)
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_340, value_343, value_345, value_346)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_338()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_348 = local_t2p_l8101_ec8d4b30dd_0.get()
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = local_t2p_l8102_84edcfc95d_1.get()
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _storage._copy_722c8d56560652(value_350, False)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = local_t2p_l8112_faa877ff70_210.get()
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = _Cell(value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(True)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = fn_t2p_rt_message_clone_ts_properties_3782__47ac141309(state, value_349, value_352, value_354, value_355)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_357 = local_t2p_l8106_2e00f4ab51_99.get()
                                _stmt_stack[-1].append(value_357)
                                value_358 = _storage._read_tag_bd2038ed2e069f(value_357, _roots.operands[-1])
                                value_359 = value_358 == 17
                                if value_359:
                                    _stmt_stack.append([])
                                    try:
                                        value_360 = local_t2p_l8101_ec8d4b30dd_0.get()
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = local_t2p_l8106_2e00f4ab51_99.get()
                                        _stmt_stack[-1].append(value_362)
                                        if value_362.tag != 17:
                                            raise PortableFault(1, None)
                                        value_363 = value_362._read(0)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = _Cell(value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = local_t2p_l8112_faa877ff70_210.get()
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = _Cell(True)
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, value_361, value_364, value_366, value_367)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_369 = local_t2p_l8106_2e00f4ab51_99.get()
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = _storage._read_tag_bd2038ed2e069f(value_369, _roots.operands[-1])
                                        value_371 = value_370 == 18
                                        if value_371:
                                            def value_372():
                                                nonlocal local_t2p_l8105_e794fc8ffb_89, local_t2p_l8107_3c2f4f19d0_186, local_t2p_l8108_696df4668b_187
                                                with _roots.heap.statement_context:
                                                    value_373 = local_t2p_l8101_ec8d4b30dd_0.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _Cell(value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = local_t2p_l8106_2e00f4ab51_99.get()
                                                    _stmt_stack[-1].append(value_375)
                                                    if value_375.tag != 18:
                                                        raise PortableFault(1, None)
                                                    value_376 = value_375._read(0)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = _Cell(value_376)
                                                    _stmt_stack[-1].append(value_377)
                                                    value_378 = local_t2p_l8112_faa877ff70_210.get()
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = _Cell(False)
                                                    _stmt_stack[-1].append(value_380)
                                                    value_381 = fn_t2p_rt_message_clone_ts_writeEntries_435_2e07c5906f(state, value_374, value_377, value_379, value_380)
                                            value_372()
                                        else:
                                            pass
            try:
                value_382 = local_t2p_l8107_3c2f4f19d0_186
                value_383 = value_382
                value_384 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, (value_383,))
                _roots.operands[0].append(value_384)
                return value_384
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

def fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, local_t2p_l8116_1907a526c8_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0"
    with state._heap.frame(state, (local_t2p_l8116_1907a526c8_0,)) as _roots:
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
                                local_t2p_l8117_ea3db3438e_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l8117_ea3db3438e_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l8118_823c42ac13_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l8118_823c42ac13_7)
                            value_10 = value_9
                        value_11 = _roots.keep(Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(value_2, value_6, value_10, False, ""))
                        local_t2p_l8119_fdd1db5f8e_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l8119_fdd1db5f8e_11)
                    value_14 = value_13
                local_t2p_l8120_0c88adeadf_14 = value_14
                _roots.scopes[-1].append(local_t2p_l8120_0c88adeadf_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l8120_0c88adeadf_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8116_1907a526c8_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_message_clone_ts_writeValue_4901__53846eafa2(state, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l8121_546dbe27fe_21 = value_21
                _roots.scopes[-1].append(local_t2p_l8121_546dbe27fe_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l8120_0c88adeadf_14
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                if value_25:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l8120_0c88adeadf_14
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_29 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0
                                        _stmt_stack[-1].append(value_29)
                                        def value_30():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_31 = _Vector([], 0)
                                                    local_t2p_l8122_c939e2bdda_31 = _roots.bind(_Cell(value_31))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_33 = _roots.keep(local_t2p_l8122_c939e2bdda_31)
                                                value_34 = value_33
                                            return value_34
                                        value_35 = _roots.keep(value_30())
                                        value_36 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(value_29, value_35))
                                        local_t2p_l8123_85346cd653_36 = _roots.bind(_Cell(value_36))
                                    value_38 = _roots.keep(local_t2p_l8123_85346cd653_36)
                                    value_39 = value_38
                                value_40 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(False, value_39, value_28))
                                local_t2p_l8124_db4b096e9b_40 = _roots.bind(_Cell(value_40))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_42 = _roots.keep(local_t2p_l8124_db4b096e9b_40)
                            value_43 = value_42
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l8121_546dbe27fe_21
                                value_45 = _storage._copy_1917ae050cf5fe(value_44, False)
                                value_46 = local_t2p_l8120_0c88adeadf_14
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                value_49 = Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(value_45, value_48)
                                local_t2p_l8125_fc8e1ef949_49 = _roots.bind(_Cell(value_49))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l8125_fc8e1ef949_49)
                            value_52 = value_51
                        value_53 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(True, value_52, ""))
                        local_t2p_l8126_43ce076d81_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l8126_43ce076d81_53)
                    value_56 = value_55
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

_linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b = False
def fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, local_t2p_l8127_59fe824234_0, local_t2p_l8128_3ea9d9f215_1):
    "Generated function: fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b"
    global _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b = True
    with state._heap.frame(state, (local_t2p_l8127_59fe824234_0, local_t2p_l8128_3ea9d9f215_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_1917ae050cf5fe(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    try:
                        value_6 = local_t2p_l8128_3ea9d9f215_1.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = local_t2p_l8127_59fe824234_0.get()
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
                value_14 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_1917ae050cf5fe(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    try:
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_18 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_1917ae050cf5fe(value_18, _roots.operands[-1])
                value_20 = value_19 == 1
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_21)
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
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_1917ae050cf5fe(value_22, _roots.operands[-1])
                value_24 = value_23 == 2
                if value_24:
                    try:
                        value_25 = local_t2p_l8127_59fe824234_0.get()
                        if value_25.tag != 2:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._read_tag_1917ae050cf5fe(value_29, _roots.operands[-1])
                value_31 = value_30 == 3
                if value_31:
                    try:
                        value_32 = local_t2p_l8127_59fe824234_0.get()
                        if value_32.tag != 3:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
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
                value_36 = local_t2p_l8127_59fe824234_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._read_tag_1917ae050cf5fe(value_36, _roots.operands[-1])
                value_38 = value_37 == 5
                if value_38:
                    try:
                        value_39 = local_t2p_l8127_59fe824234_0.get()
                        if value_39.tag != 5:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        value_41 = value_40
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, (value_41,))
                        _roots.operands[0].append(value_42)
                        return value_42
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
                value_43 = local_t2p_l8127_59fe824234_0.get()
                if value_43.tag != 4:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                _roots.operands[0].append(value_46)
                return value_46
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

def fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, local_t2p_l8129_9b748db26f_0, local_t2p_l8130_c7e7499988_1, local_t2p_l8131_c192094978_2, local_t2p_l8132_135451a2d7_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961"
    with state._heap.frame(state, (local_t2p_l8129_9b748db26f_0, local_t2p_l8130_c7e7499988_1, local_t2p_l8131_c192094978_2, local_t2p_l8132_135451a2d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8132_135451a2d7_3.get()
                if value_5:
                    value_6 = 2.0
                else:
                    value_6 = 1.0
                local_t2p_l8133_16df63ad27_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l8134_f64d5ef133_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l8134_f64d5ef133_7
                            value_10 = local_t2p_l8130_c7e7499988_1.get()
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
                                    value_19 = local_t2p_l8130_c7e7499988_1.get()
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
                                    value_23 = local_t2p_l8134_f64d5ef133_7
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
                                    value_27 = _storage._copy_1917ae050cf5fe(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l8131_c192094978_2.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_28, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l8135_dc4d42cd31_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l8135_dc4d42cd31_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l8129_9b748db26f_0.get()
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l8135_dc4d42cd31_31
                                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = value_36.capacity
                                    try:
                                        value_36.cells.append(_Cell(value_38))
                                        value_40 = len(value_36.cells)
                                        value_36.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                        if value_36.capacity != value_39:
                                            value_36.owner = object()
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
                                    value_41 = local_t2p_l8129_9b748db26f_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l8132_135451a2d7_3.get()
                                    if value_45:
                                        value_47 = local_t2p_l8130_c7e7499988_1.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l8134_f64d5ef133_7
                                        value_52 = value_51 + 1.0
                                        value_53 = value_52
                                        if math.isnan(value_53):
                                            value_53 = 0
                                        elif math.isinf(value_53):
                                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                        else:
                                            value_53 = int(value_53)
                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                        if value_54 < 0 or value_54 >= len(value_50.cells):
                                            raise PortableFault(1, None)
                                        value_55 = value_50.cells[value_54].get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _storage._copy_1917ae050cf5fe(value_55, False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l8131_c192094978_2.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_57, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_46 = value_60
                                    else:
                                        value_61 = local_t2p_l8135_dc4d42cd31_31
                                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                                        _stmt_stack[-1].append(value_62)
                                        value_46 = value_62
                                    value_63 = value_44.capacity
                                    try:
                                        value_44.cells.append(_Cell(value_46))
                                        value_64 = len(value_44.cells)
                                        value_44.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                        if value_44.capacity != value_63:
                                            value_44.owner = object()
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
                                    value_65 = local_t2p_l8129_9b748db26f_0.get()
                                    _stmt_stack[-1].append(value_65)
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                                    _stmt_stack[-1].append(value_67)
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = value_68.capacity
                                    try:
                                        value_68.cells.append(_Cell(True))
                                        value_70 = len(value_68.cells)
                                        value_68.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                        if value_68.capacity != value_69:
                                            value_68.owner = object()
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
                                    value_71 = None
                                    try:
                                        value_73 = local_t2p_l8129_9b748db26f_0.get()
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        value_72 = value_74
                                    except PortableFault as value_75:
                                        value_71 = value_75
                                        value_72 = None
                                    value_76 = local_t2p_l8129_9b748db26f_0.get()
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                                    value_79 = value_78 + 1.0
                                    if value_71 is not None:
                                        raise value_71
                                    value_72._cell(3).value = value_79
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
                                value_80 = local_t2p_l8134_f64d5ef133_7
                                value_81 = local_t2p_l8133_16df63ad27_6
                                value_82 = value_80 + value_81
                                local_t2p_l8134_f64d5ef133_7 = value_82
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

_linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6 = False
def fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, local_t2p_l8136_4ce396432e_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6"
    global _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6 = True
    with state._heap.frame(state, (local_t2p_l8136_4ce396432e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l8137_d119f785cd_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l8137_d119f785cd_2)
                    value_5 = value_4
                local_t2p_l8138_b3b4548175_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l8139_93ede0801c_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l8139_93ede0801c_6
                            value_9 = local_t2p_l8136_4ce396432e_0.get()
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
                                    value_18 = local_t2p_l8136_4ce396432e_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = local_t2p_l8139_93ede0801c_6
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
                                    local_t2p_l8140_9c520951ad_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_27 = local_t2p_l8140_9c520951ad_25.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                    value_30 = value_29 == "array"
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l8139_93ede0801c_6
                                            try:
                                                value_32 = local_t2p_l8140_9c520951ad_25.get()
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                                local_t2p_l8141_213027aaa1_34 = value_34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l8142_6ccb26027d_35 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_37 = local_t2p_l8142_6ccb26027d_35
                                                            value_38 = local_t2p_l8140_9c520951ad_25.get()
                                                            if value_38 is None:
                                                                raise PortableFault(1, None)
                                                            value_39 = value_38.get()
                                                            value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                            value_41 = value_37 < value_40
                                                            value_42 = value_41
                                                            if value_41:
                                                                value_43 = local_t2p_l8141_213027aaa1_34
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
                                                                value_45 = local_t2p_l8142_6ccb26027d_35
                                                                value_46 = local_t2p_l8140_9c520951ad_25.get()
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
                                                                    value_55 = local_t2p_l8140_9c520951ad_25.get()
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
                                                                    value_59 = local_t2p_l8142_6ccb26027d_35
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
                                                                            value_63 = local_t2p_l8142_6ccb26027d_35
                                                                            local_t2p_l8143_2821458188_63 = value_63
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_65 = local_t2p_l8143_2821458188_63
                                                                        value_66 = value_65 == 0.0
                                                                        if value_66:
                                                                            value_67 = "0"
                                                                        else:
                                                                            value_68 = local_t2p_l8143_2821458188_63
                                                                            value_69 = _roots.keep(_t2p_float_text(value_68, 64, "Decimal"))
                                                                            value_67 = value_69
                                                                        value_70 = _roots.keep(value_67)
                                                                    value_71 = "" + value_70
                                                                    value_72 = value_62 != value_71
                                                                    value_54 = value_72
                                                                if value_54:
                                                                    try:
                                                                        local_t2p_l8141_213027aaa1_34 = False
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
                                                                value_73 = local_t2p_l8142_6ccb26027d_35
                                                                value_74 = value_73 + 1.0
                                                                local_t2p_l8142_6ccb26027d_35 = value_74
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
                                                value_75 = local_t2p_l8141_213027aaa1_34
                                                if value_75:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_76 = _Vector([], 0)
                                                                    local_t2p_l8144_1010d18da4_76 = _roots.bind(_Cell(value_76))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_78 = _roots.keep(local_t2p_l8144_1010d18da4_76)
                                                                value_79 = value_78
                                                            local_t2p_l8145_bfff2d675b_79 = value_79
                                                            _roots.scopes[-1].append(local_t2p_l8145_bfff2d675b_79)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l8146_7a504ecc3d_80 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_82 = local_t2p_l8146_7a504ecc3d_80
                                                                        value_83 = local_t2p_l8140_9c520951ad_25.get()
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
                                                                            value_88 = local_t2p_l8145_bfff2d675b_79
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
                                                                            value_93 = local_t2p_l8146_7a504ecc3d_80
                                                                            value_94 = value_93 + 1.0
                                                                            local_t2p_l8146_7a504ecc3d_80 = value_94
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
                                                            value_95 = local_t2p_l8138_b3b4548175_5.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            if value_95 is None:
                                                                raise PortableFault(1, None)
                                                            value_96 = value_95.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = local_t2p_l8145_bfff2d675b_79
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_98)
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
                                                        value_102 = local_t2p_l8138_b3b4548175_5.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        if value_102 is None:
                                                            raise PortableFault(1, None)
                                                        value_103 = value_102.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = local_t2p_l8140_9c520951ad_25.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_105 = value_104.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, value_107)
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
                                            nonlocal local_t2p_l8139_93ede0801c_6
                                            with _roots.heap.statement_context:
                                                value_112 = local_t2p_l8140_9c520951ad_25.get()
                                                _stmt_stack[-1].append(value_112)
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                                value_115 = value_114 == "map"
                                                value_116 = value_115
                                                if not value_115:
                                                    value_117 = local_t2p_l8140_9c520951ad_25.get()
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
                                                            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
                                                            _stmt_stack[-1].append(value_121)
                                                            local_t2p_l8147_4acfb7e6cc_121 = value_121
                                                            _roots.scopes[-1].append(local_t2p_l8147_4acfb7e6cc_121)
                                                        with _roots.heap.statement_context:
                                                            value_123 = local_t2p_l8138_b3b4548175_5.get()
                                                            _stmt_stack[-1].append(value_123)
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l8140_9c520951ad_25.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            if value_125 is None:
                                                                raise PortableFault(1, None)
                                                            value_126 = value_125.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                                                            value_128 = value_127 == "map"
                                                            if value_128:
                                                                value_130 = state.global_t2p_rt_message_clone_ts_mapPrototype_885_e44c8af49e.get()
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = _storage._copy_722c8d56560652(value_130, False)
                                                                _stmt_stack[-1].append(value_131)
                                                                value_129 = value_131
                                                            else:
                                                                value_132 = state.global_t2p_rt_message_clone_ts_setPrototype_890_fe35d4546f.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_129 = value_133
                                                            value_134 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = local_t2p_l8140_9c520951ad_25.get()
                                                            _stmt_stack[-1].append(value_135)
                                                            if value_135 is None:
                                                                raise PortableFault(1, None)
                                                            value_136 = value_135.get()
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                                                            value_138 = value_137 == "map"
                                                            if value_138:
                                                                value_140 = local_t2p_l8147_4acfb7e6cc_121
                                                                value_141 = value_140
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_141,))
                                                                _stmt_stack[-1].append(value_142)
                                                                value_139 = value_142
                                                            else:
                                                                value_143 = local_t2p_l8147_4acfb7e6cc_121
                                                                value_144 = value_143
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (value_144,))
                                                                _stmt_stack[-1].append(value_145)
                                                                value_139 = value_145
                                                            value_146 = _Cell(value_139)
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_134, value_146)
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = _Cell(value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_148)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = value_124.capacity
                                                            try:
                                                                value_124.cells.append(_Cell(value_149))
                                                                value_151 = len(value_124.cells)
                                                                value_124.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                                                                if value_124.capacity != value_150:
                                                                    value_124.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_152 = local_t2p_l8138_b3b4548175_5.get()
                                                        _stmt_stack[-1].append(value_152)
                                                        if value_152 is None:
                                                            raise PortableFault(1, None)
                                                        value_153 = value_152.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = value_153.capacity
                                                        try:
                                                            value_153.cells.append(_Cell(value_154))
                                                            value_156 = len(value_153.cells)
                                                            value_153.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                                            if value_153.capacity != value_155:
                                                                value_153.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                        value_111()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_157 = local_t2p_l8139_93ede0801c_6
                                value_158 = value_157 + 1.0
                                local_t2p_l8139_93ede0801c_6 = value_158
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
                    local_t2p_l8148_5c627db171_158 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_160 = local_t2p_l8148_5c627db171_158
                            value_161 = local_t2p_l8136_4ce396432e_0.get()
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            value_165 = len(value_164.cells)
                            value_166 = int(value_165) & ((1 << 64) - 1)
                            value_167 = float(value_166)
                            value_168 = value_160 < value_167
                            value_169 = value_168
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_169:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_170 = local_t2p_l8136_4ce396432e_0.get()
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_173 = value_172.get()
                                    value_174 = local_t2p_l8148_5c627db171_158
                                    value_175 = value_174
                                    if math.isnan(value_175):
                                        value_175 = 0
                                    elif math.isinf(value_175):
                                        value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                                    else:
                                        value_175 = int(value_175)
                                    value_176 = int(value_175) & ((1 << 64) - 1)
                                    if value_176 < 0 or value_176 >= len(value_173.cells):
                                        raise PortableFault(1, None)
                                    value_177 = value_173.cells[value_176].get()
                                    local_t2p_l8149_010409d767_177 = _roots.bind(_Cell(value_177))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_179 = local_t2p_l8138_b3b4548175_5.get()
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_181 = local_t2p_l8148_5c627db171_158
                                    value_182 = value_181
                                    if math.isnan(value_182):
                                        value_182 = 0
                                    elif math.isinf(value_182):
                                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                    else:
                                        value_182 = int(value_182)
                                    value_183 = int(value_182) & ((1 << 64) - 1)
                                    if value_183 < 0 or value_183 >= len(value_180.cells):
                                        raise PortableFault(1, None)
                                    value_184 = value_180.cells[value_183].get()
                                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                                    local_t2p_l8150_2c4a9c6955_185 = _roots.bind(_Cell(value_185))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_187 = local_t2p_l8150_2c4a9c6955_185.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _storage._read_tag_722c8d56560652(value_187, _roots.operands[-1])
                                    value_189 = value_188 != 7
                                    if value_189:
                                        def value_190():
                                            nonlocal local_t2p_l8148_5c627db171_158
                                            _stmt_stack.append([])
                                            try:
                                                value_191 = _Cell("t2p: invalid private message allocation")
                                                _stmt_stack[-1].append(value_191)
                                                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_191)
                                                _stmt_stack[-1].append(value_192)
                                                _roots.operands[0].append(value_192)
                                                return (value_192,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_190()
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
                                    value_193 = local_t2p_l8150_2c4a9c6955_185.get()
                                    if value_193.tag != 7:
                                        raise PortableFault(1, None)
                                    value_194 = value_193._read(0)
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    value_196 = (value_195._fields[6].get() if value_195._addressed & (1 << 6) else value_195._fields[6])
                                    value_197 = _storage._copy_bd2038ed2e069f(value_196, False)
                                    local_t2p_l8151_bd63e1409b_197 = _roots.bind(_Cell(value_197))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_199 = local_t2p_l8151_bd63e1409b_197.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _storage._read_tag_bd2038ed2e069f(value_199, _roots.operands[-1])
                                    value_201 = value_200 == 17
                                    if value_201:
                                        def value_202():
                                            nonlocal local_t2p_l8148_5c627db171_158
                                            _stmt_stack.append([])
                                            try:
                                                value_203 = local_t2p_l8151_bd63e1409b_197.get()
                                                _stmt_stack[-1].append(value_203)
                                                if value_203.tag != 17:
                                                    raise PortableFault(1, None)
                                                value_204 = value_203._read(0)
                                                _stmt_stack[-1].append(value_204)
                                                value_205 = _Cell(value_204)
                                                _stmt_stack[-1].append(value_205)
                                                value_206 = local_t2p_l8149_010409d767_177.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = _Cell(value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = local_t2p_l8138_b3b4548175_5.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = _Cell(value_208)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _Cell(True)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, value_205, value_207, value_209, value_210)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
                                    else:
                                        def value_212():
                                            nonlocal local_t2p_l8148_5c627db171_158
                                            with _roots.heap.statement_context:
                                                value_213 = local_t2p_l8151_bd63e1409b_197.get()
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = _storage._read_tag_bd2038ed2e069f(value_213, _roots.operands[-1])
                                                value_215 = value_214 == 18
                                                if value_215:
                                                    with _roots.heap.statement_context:
                                                        value_216 = local_t2p_l8151_bd63e1409b_197.get()
                                                        _stmt_stack[-1].append(value_216)
                                                        if value_216.tag != 18:
                                                            raise PortableFault(1, None)
                                                        value_217 = value_216._read(0)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = local_t2p_l8149_010409d767_177.get()
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = local_t2p_l8138_b3b4548175_5.get()
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(False)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = fn_t2p_rt_message_clone_ts_readEntries_9782_8df740f961(state, value_218, value_220, value_222, value_223)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l8152_893a3d0b0d_224 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_226 = local_t2p_l8152_893a3d0b0d_224
                                                                    value_227 = local_t2p_l8149_010409d767_177.get()
                                                                    if value_227 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_228 = value_227.get()
                                                                    value_229 = (value_228._fields[3].get() if value_228._addressed & (1 << 3) else value_228._fields[3])
                                                                    if value_229 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_230 = value_229.get()
                                                                    value_231 = len(value_230.cells)
                                                                    value_232 = int(value_231) & ((1 << 64) - 1)
                                                                    value_233 = float(value_232)
                                                                    value_234 = value_226 < value_233
                                                                    value_235 = value_234
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_235:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_236 = local_t2p_l8149_010409d767_177.get()
                                                                            _stmt_stack[-1].append(value_236)
                                                                            if value_236 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_237 = value_236.get()
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                                                                            _stmt_stack[-1].append(value_238)
                                                                            if value_238 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_239 = value_238.get()
                                                                            _stmt_stack[-1].append(value_239)
                                                                            value_240 = local_t2p_l8152_893a3d0b0d_224
                                                                            value_241 = value_240
                                                                            if math.isnan(value_241):
                                                                                value_241 = 0
                                                                            elif math.isinf(value_241):
                                                                                value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                                                            else:
                                                                                value_241 = int(value_241)
                                                                            value_242 = int(value_241) & ((1 << 64) - 1)
                                                                            if value_242 < 0 or value_242 >= len(value_239.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_243 = value_239.cells[value_242].get()
                                                                            _stmt_stack[-1].append(value_243)
                                                                            value_244 = _storage._copy_1917ae050cf5fe(value_243, False)
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_245 = _Cell(value_244)
                                                                            _stmt_stack[-1].append(value_245)
                                                                            value_246 = local_t2p_l8138_b3b4548175_5.get()
                                                                            _stmt_stack[-1].append(value_246)
                                                                            value_247 = _Cell(value_246)
                                                                            _stmt_stack[-1].append(value_247)
                                                                            value_248 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_245, value_247)
                                                                            _stmt_stack[-1].append(value_248)
                                                                            local_t2p_l8153_014d97c1bb_248 = value_248
                                                                            _roots.scopes[-1].append(local_t2p_l8153_014d97c1bb_248)
                                                                        with _roots.heap.statement_context:
                                                                            value_250 = local_t2p_l8149_010409d767_177.get()
                                                                            _stmt_stack[-1].append(value_250)
                                                                            if value_250 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_251 = value_250.get()
                                                                            _stmt_stack[-1].append(value_251)
                                                                            value_252 = (value_251._fields[3].get() if value_251._addressed & (1 << 3) else value_251._fields[3])
                                                                            _stmt_stack[-1].append(value_252)
                                                                            if value_252 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_253 = value_252.get()
                                                                            _stmt_stack[-1].append(value_253)
                                                                            value_254 = local_t2p_l8152_893a3d0b0d_224
                                                                            value_255 = value_254
                                                                            if math.isnan(value_255):
                                                                                value_255 = 0
                                                                            elif math.isinf(value_255):
                                                                                value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                                                                            else:
                                                                                value_255 = int(value_255)
                                                                            value_256 = int(value_255) & ((1 << 64) - 1)
                                                                            if value_256 < 0 or value_256 >= len(value_253.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_257 = value_253.cells[value_256].get()
                                                                            value_258 = _Cell(value_257)
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_258)
                                                                            local_t2p_l8154_239e9d8a2b_259 = value_259
                                                                        with _roots.heap.statement_context:
                                                                            value_261 = local_t2p_l8151_bd63e1409b_197.get()
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = _storage._read_tag_bd2038ed2e069f(value_261, _roots.operands[-1])
                                                                            value_263 = value_262 == 3
                                                                            value_264 = value_263
                                                                            if value_263:
                                                                                value_265 = local_t2p_l8154_239e9d8a2b_259
                                                                                value_266 = value_265 >= 0.0
                                                                                value_264 = value_266
                                                                            if value_264:
                                                                                with _roots.heap.statement_context:
                                                                                    value_267 = local_t2p_l8150_2c4a9c6955_185.get()
                                                                                    _stmt_stack[-1].append(value_267)
                                                                                    value_268 = _storage._copy_722c8d56560652(value_267, False)
                                                                                    _stmt_stack[-1].append(value_268)
                                                                                    value_269 = _Cell(value_268)
                                                                                    _stmt_stack[-1].append(value_269)
                                                                                    value_270 = local_t2p_l8149_010409d767_177.get()
                                                                                    _stmt_stack[-1].append(value_270)
                                                                                    if value_270 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_271 = value_270.get()
                                                                                    _stmt_stack[-1].append(value_271)
                                                                                    value_272 = (value_271._fields[3].get() if value_271._addressed & (1 << 3) else value_271._fields[3])
                                                                                    _stmt_stack[-1].append(value_272)
                                                                                    if value_272 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_273 = value_272.get()
                                                                                    _stmt_stack[-1].append(value_273)
                                                                                    value_274 = local_t2p_l8152_893a3d0b0d_224
                                                                                    value_275 = value_274
                                                                                    if math.isnan(value_275):
                                                                                        value_275 = 0
                                                                                    elif math.isinf(value_275):
                                                                                        value_275 = ((1 << 64) - 1) if value_275 > 0 else 0
                                                                                    else:
                                                                                        value_275 = int(value_275)
                                                                                    value_276 = int(value_275) & ((1 << 64) - 1)
                                                                                    if value_276 < 0 or value_276 >= len(value_273.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_277 = value_273.cells[value_276].get()
                                                                                    value_278 = _Cell(value_277)
                                                                                    _stmt_stack[-1].append(value_278)
                                                                                    value_279 = local_t2p_l8153_014d97c1bb_248
                                                                                    value_280 = _storage._copy_722c8d56560652(value_279, False)
                                                                                    _stmt_stack[-1].append(value_280)
                                                                                    value_281 = _Cell(value_280)
                                                                                    _stmt_stack[-1].append(value_281)
                                                                                    value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_269, value_278, value_281)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_283 = local_t2p_l8150_2c4a9c6955_185.get()
                                                                                    _stmt_stack[-1].append(value_283)
                                                                                    if value_283.tag != 7:
                                                                                        raise PortableFault(1, None)
                                                                                    value_284 = value_283._read(0)
                                                                                    _stmt_stack[-1].append(value_284)
                                                                                    value_285 = _Cell(value_284)
                                                                                    _stmt_stack[-1].append(value_285)
                                                                                    value_286 = local_t2p_l8149_010409d767_177.get()
                                                                                    _stmt_stack[-1].append(value_286)
                                                                                    if value_286 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_287 = value_286.get()
                                                                                    _stmt_stack[-1].append(value_287)
                                                                                    value_288 = (value_287._fields[3].get() if value_287._addressed & (1 << 3) else value_287._fields[3])
                                                                                    _stmt_stack[-1].append(value_288)
                                                                                    if value_288 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_289 = value_288.get()
                                                                                    _stmt_stack[-1].append(value_289)
                                                                                    value_290 = local_t2p_l8152_893a3d0b0d_224
                                                                                    value_291 = value_290
                                                                                    if math.isnan(value_291):
                                                                                        value_291 = 0
                                                                                    elif math.isinf(value_291):
                                                                                        value_291 = ((1 << 64) - 1) if value_291 > 0 else 0
                                                                                    else:
                                                                                        value_291 = int(value_291)
                                                                                    value_292 = int(value_291) & ((1 << 64) - 1)
                                                                                    if value_292 < 0 or value_292 >= len(value_289.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_293 = value_289.cells[value_292].get()
                                                                                    value_294 = _Cell(value_293)
                                                                                    _stmt_stack[-1].append(value_294)
                                                                                    value_295 = local_t2p_l8153_014d97c1bb_248
                                                                                    value_296 = _storage._copy_722c8d56560652(value_295, False)
                                                                                    _stmt_stack[-1].append(value_296)
                                                                                    value_297 = _Cell(value_296)
                                                                                    _stmt_stack[-1].append(value_297)
                                                                                    value_298 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    value_299 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_299)
                                                                                    value_300 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_300)
                                                                                    value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_285, value_294, value_297, value_298, value_299, value_300)
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_302 = local_t2p_l8152_893a3d0b0d_224
                                                                        value_303 = value_302 + 1.0
                                                                        local_t2p_l8152_893a3d0b0d_224 = value_303
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                        value_212()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_304 = local_t2p_l8148_5c627db171_158
                                value_305 = value_304 + 1.0
                                local_t2p_l8148_5c627db171_158 = value_305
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
                value_306 = local_t2p_l8136_4ce396432e_0.get()
                _stmt_stack[-1].append(value_306)
                if value_306 is None:
                    raise PortableFault(1, None)
                value_307 = value_306.get()
                _stmt_stack[-1].append(value_307)
                value_308 = (value_307._fields[0].get() if value_307._addressed & (1 << 0) else value_307._fields[0])
                _stmt_stack[-1].append(value_308)
                value_309 = _storage._copy_1917ae050cf5fe(value_308, False)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = local_t2p_l8138_b3b4548175_5.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = fn_t2p_rt_message_clone_ts_readValue_9249___dec7add80b(state, value_310, value_312)
                _stmt_stack[-1].append(value_313)
                _roots.operands[0].append(value_313)
                return value_313
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a = False
def fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a(state):
    "Generated function: fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a"
    global _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, value_3)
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

_linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16 = False
def fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16(state):
    "Generated function: fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16"
    global _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, value_3)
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

_linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933 = False
def fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933, unit_51fda80c043a
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77 = False
def fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77, unit_51fda80c043a
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4 = False
def fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_759e0f06c3.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._copy_722c8d56560652(value_1, False)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("prototype")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5 = False
def fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_8964eccd56.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._copy_722c8d56560652(value_1, False)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("prototype")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee = False
def fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee(state):
    "Generated function: fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee"
    global _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee = True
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
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_728a2c1535(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_728a2c1535"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_mapPrototype_885_50247b3c9a(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_3925bad241(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_3925bad241"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_setPrototype_890_0f204ccd16(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_2aa32e93f0(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_2aa32e93f0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakMapConstruct_e2c255c933(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_6fb6e5e1fd(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_6fb6e5e1fd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakSetConstruct_4cfe4d9e77(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_434487bbe5(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_434487bbe5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakMapPrototype_a6356b39f4(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_01febd4b9a(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_01febd4b9a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakSetPrototype_e9a9cf70d5(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_7e5f4de431(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_7e5f4de431"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_baseToString_917_c7504c99ee(state)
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
