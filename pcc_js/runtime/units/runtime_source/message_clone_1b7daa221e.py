# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_message_clone_ts_JsMessageNode_97_5144653ef9(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f7334613733346436353733373336313637363534653666363436353566333933373335"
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

class Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f733461373334643635373337333631363736353533366536313730373336383666373435663331333133303334"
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

class Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f733461373334643635373337333631363736353537373236393734363535323635373337353663373435663331333433323337"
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

class Type_t2p_rt_message_clone_ts_Writer_1522____022cba6110(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f7335373732363937343635373235663331333533323332"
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
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636643635373337333631363736353566363336633666366536353566373437335f73346137333464363537333733363136373635353636313663373536353566333633343336"
    __slots__ = ()
Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(0, ())
Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_1 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(1, ())

def fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4(state, local_t2p_l6049_38bd0eb97f_0, local_t2p_l6050_bff4c1e763_1):
    "Generated function: fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4"
    with state._heap.frame(state, (local_t2p_l6049_38bd0eb97f_0, local_t2p_l6050_bff4c1e763_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l6049_38bd0eb97f_0.get()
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
                    value_10 = local_t2p_l6049_38bd0eb97f_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l6050_bff4c1e763_1.get()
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

def fn_t2p_rt_message_clone_ts_hasLocal_2118____8bcfc016ee(state, local_t2p_l6051_01f6e28422_0, local_t2p_l6052_5f2e05452c_1) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_hasLocal_2118____8bcfc016ee"
    with state._heap.frame(state, (local_t2p_l6051_01f6e28422_0, local_t2p_l6052_5f2e05452c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6053_ea9845e816_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6053_ea9845e816_2
                            value_5 = local_t2p_l6051_01f6e28422_0.get()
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
                                    value_14 = local_t2p_l6051_01f6e28422_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l6053_ea9845e816_2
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
                                    local_t2p_l6054_c507c289df_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l6054_c507c289df_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l6054_c507c289df_21
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                                    value_27 = value_26 == 4
                                    value_28 = value_27
                                    if value_27:
                                        value_29 = local_t2p_l6054_c507c289df_21
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 4:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        value_33 = local_t2p_l6052_5f2e05452c_1.get()
                                        value_34 = value_32 == value_33
                                        value_28 = value_34
                                    if value_28:
                                        def value_35():
                                            nonlocal local_t2p_l6053_ea9845e816_2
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
                                value_36 = local_t2p_l6053_ea9845e816_2
                                value_37 = value_36 + 1.0
                                local_t2p_l6053_ea9845e816_2 = value_37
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

_linked_fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54 = False
def fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54(state, local_t2p_l6055_5db51e4583_0, local_t2p_l6056_ba0ceea7e8_1, local_t2p_l6057_e8fd1d649a_2) -> bool:
    "Generated function: fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54"
    global _linked_fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54, unit_232313f05355
    if not _linked_fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54 = True
    with state._heap.frame(state, (local_t2p_l6055_5db51e4583_0, local_t2p_l6056_ba0ceea7e8_1, local_t2p_l6057_e8fd1d649a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6058_64d7e981f6_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l6058_64d7e981f6_3
                            value_6 = local_t2p_l6055_5db51e4583_0.get()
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
                                    value_15 = local_t2p_l6055_5db51e4583_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l6058_64d7e981f6_3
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
                                    local_t2p_l6059_1f50684063_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l6059_1f50684063_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                                    value_28 = value_27 == 4
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l6059_1f50684063_22.get()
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
                                        value_34 = local_t2p_l6056_ba0ceea7e8_1.get()
                                        value_35 = value_33 == value_34
                                        value_29 = value_35
                                    if value_29:
                                        def value_36():
                                            nonlocal local_t2p_l6058_64d7e981f6_3
                                            with _roots.heap.statement_context:
                                                value_37 = local_t2p_l6059_1f50684063_22.get()
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                                value_40 = not (value_39)
                                                value_41 = value_40
                                                if value_40:
                                                    value_42 = local_t2p_l6059_1f50684063_22.get()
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
                                                    value_47 = local_t2p_l6059_1f50684063_22.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l6057_e8fd1d649a_2.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_51, value_54)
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
                                value_56 = local_t2p_l6058_64d7e981f6_3
                                value_57 = value_56 + 1.0
                                local_t2p_l6058_64d7e981f6_3 = value_57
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

_linked_fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829 = False
def fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829(state, local_t2p_l6060_dd41777e4d_0, local_t2p_l6061_cac10c3834_1, local_t2p_l6062_b18adb62a1_2, local_t2p_l6063_7ac0a2d96b_3, local_t2p_l6064_d0799c9a9d_4):
    "Generated function: fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829"
    global _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829, unit_232313f05355, unit_73e301235121, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829 = True
    with state._heap.frame(state, (local_t2p_l6060_dd41777e4d_0, local_t2p_l6061_cac10c3834_1, local_t2p_l6062_b18adb62a1_2, local_t2p_l6063_7ac0a2d96b_3, local_t2p_l6064_d0799c9a9d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6065_e7dc228cf4_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6062_b18adb62a1_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 6
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6061_cac10c3834_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l6062_b18adb62a1_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_13, value_16)
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l6062_b18adb62a1_2.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19.tag != 6:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_23, value_27)
                            value_18 = value_28
                        value_29 = value_18
                        if value_18:
                            value_30 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = value_32.tag
                            value_34 = value_33 == 1
                            value_29 = value_34
                        value_35 = value_29
                        if value_29:
                            value_36 = local_t2p_l6061_cac10c3834_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("constructor")
                            _stmt_stack[-1].append(value_38)
                            value_39 = fn_t2p_rt_message_clone_ts_hasLocal_2118____8bcfc016ee(state, value_37, value_38)
                            value_40 = not (value_39)
                            value_35 = value_40
                        value_41 = value_35
                        if value_35:
                            value_42 = local_t2p_l6061_cac10c3834_1.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("toString")
                            _stmt_stack[-1].append(value_44)
                            value_45 = fn_t2p_rt_message_clone_ts_hasLocal_2118____8bcfc016ee(state, value_43, value_44)
                            value_46 = not (value_45)
                            value_41 = value_46
                        value_47 = value_41
                        if value_41:
                            value_48 = local_t2p_l6062_b18adb62a1_2.get()
                            _stmt_stack[-1].append(value_48)
                            if value_48.tag != 6:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("toString")
                            _stmt_stack[-1].append(value_51)
                            value_52 = fn_t2p_rt_message_clone_ts_hasLocal_2118____8bcfc016ee(state, value_50, value_51)
                            value_53 = not (value_52)
                            value_47 = value_53
                        value_54 = value_47
                        if value_47:
                            value_55 = local_t2p_l6062_b18adb62a1_2.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55.tag != 6:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("constructor")
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l6063_7ac0a2d96b_3.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54(state, value_57, value_58, value_61)
                            value_54 = value_62
                        value_63 = value_54
                        if value_54:
                            value_64 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("toString")
                            _stmt_stack[-1].append(value_66)
                            value_67 = state.global_t2p_rt_message_clone_ts_baseToString_889_e279a516bc.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = fn_t2p_rt_message_clone_ts_unchangedData_23_b7340c7c54(state, value_65, value_66, value_69)
                            value_63 = value_70
                        local_t2p_l6065_e7dc228cf4_5 = value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l6065_e7dc228cf4_5
                value_72 = not (value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("t2p: message clone diagnostics need the original native prototype profile")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_73)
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
                        value_75 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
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
                value_76 = local_t2p_l6060_dd41777e4d_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l6064_d0799c9a9d_4.get()
                value_79 = "#<" + value_78
                value_80 = value_79 + ">"
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4(state, value_77, value_81)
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

_linked_fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3 = False
def fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3(state, local_t2p_l6066_f3c2e44fb9_0, local_t2p_l6067_123ebec3e9_1, local_t2p_l6068_372189a4d8_2, local_t2p_l6069_29f07ea5fa_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3"
    global _linked_fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3 = True
    with state._heap.frame(state, (local_t2p_l6066_f3c2e44fb9_0, local_t2p_l6067_123ebec3e9_1, local_t2p_l6068_372189a4d8_2, local_t2p_l6069_29f07ea5fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6067_123ebec3e9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l6070_b7ee1bb986_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6070_b7ee1bb986_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6071_3e049a1d6a_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l6071_3e049a1d6a_9
                            value_12 = local_t2p_l6070_b7ee1bb986_8
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                            if value_17:
                                value_19 = local_t2p_l6066_f3c2e44fb9_0.get()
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
                                value_24 = local_t2p_l6070_b7ee1bb986_8
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l6071_3e049a1d6a_9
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
                                local_t2p_l6072_b1b620b779_29 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l6069_29f07ea5fa_3.get()
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l6072_b1b620b779_29
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_34)
                                    value_36 = value_35 < 0.0
                                    value_32 = value_36
                                value_37 = value_32
                                if value_32:
                                    value_38 = local_t2p_l6067_123ebec3e9_1.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l6072_b1b620b779_29
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_40, value_42)
                                    value_37 = value_43
                                if value_37:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_44 = local_t2p_l6067_123ebec3e9_1.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l6072_b1b620b779_29
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l6073_de8a8a20ba_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l6073_de8a8a20ba_49)
                                        with _roots.heap.statement_context:
                                            value_51 = local_t2p_l6068_372189a4d8_2.get()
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
                                            value_55 = local_t2p_l6072_b1b620b779_29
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
                                            value_58 = local_t2p_l6068_372189a4d8_2.get()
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
                                            value_62 = local_t2p_l6066_f3c2e44fb9_0.get()
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = local_t2p_l6073_de8a8a20ba_49
                                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d(state, value_63, value_66)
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
                                value_70 = local_t2p_l6071_3e049a1d6a_9
                                value_71 = value_70 + 1.0
                                local_t2p_l6071_3e049a1d6a_9 = value_71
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

def fn_t2p_rt_message_clone_ts_writeEntries_428_87eddaa950(state, local_t2p_l6074_3277fde90f_0, local_t2p_l6075_e6ee012cd4_1, local_t2p_l6076_267c96ed25_2, local_t2p_l6077_c351debd6b_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_writeEntries_428_87eddaa950"
    with state._heap.frame(state, (local_t2p_l6074_3277fde90f_0, local_t2p_l6075_e6ee012cd4_1, local_t2p_l6076_267c96ed25_2, local_t2p_l6077_c351debd6b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l6078_db6cc573d9_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6078_db6cc573d9_5)
                    value_8 = value_7
                local_t2p_l6079_bb67c1a7d3_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6080_f62c668436_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l6080_f62c668436_9
                            value_12 = local_t2p_l6075_e6ee012cd4_1.get()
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
                                value_21 = local_t2p_l6075_e6ee012cd4_1.get()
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
                                value_25 = local_t2p_l6080_f62c668436_9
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
                                        value_29 = local_t2p_l6079_bb67c1a7d3_8.get()
                                        _stmt_stack[-1].append(value_29)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l6075_e6ee012cd4_1.get()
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
                                        value_35 = local_t2p_l6080_f62c668436_9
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
                                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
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
                                        value_42 = local_t2p_l6077_c351debd6b_3.get()
                                        if value_42:
                                            def value_43():
                                                nonlocal local_t2p_l6080_f62c668436_9
                                                with _roots.heap.statement_context:
                                                    value_44 = local_t2p_l6079_bb67c1a7d3_8.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    if value_44 is None:
                                                        raise PortableFault(1, None)
                                                    value_45 = value_44.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l6075_e6ee012cd4_1.get()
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
                                                    value_50 = local_t2p_l6080_f62c668436_9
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
                                                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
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
                                value_57 = local_t2p_l6080_f62c668436_9
                                value_58 = value_57 + 1.0
                                local_t2p_l6080_f62c668436_9 = value_58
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
                    local_t2p_l6081_ffa6c761aa_58 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_60 = local_t2p_l6081_ffa6c761aa_58
                            value_61 = local_t2p_l6079_bb67c1a7d3_8.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = len(value_62.cells)
                            value_64 = int(value_63) & ((1 << 64) - 1)
                            value_65 = float(value_64)
                            value_66 = value_60 < value_65
                            value_67 = value_66
                            if value_66:
                                value_68 = local_t2p_l6074_3277fde90f_0.get()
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
                                value_73 = local_t2p_l6076_267c96ed25_2.get()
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
                                value_77 = local_t2p_l6074_3277fde90f_0.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l6079_bb67c1a7d3_8.get()
                                _stmt_stack[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l6081_ffa6c761aa_58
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
                                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d(state, value_78, value_86)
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
                                value_90 = local_t2p_l6081_ffa6c761aa_58
                                value_91 = value_90 + 1.0
                                local_t2p_l6081_ffa6c761aa_58 = value_91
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

_linked_fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d = False
def fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d(state, local_t2p_l6082_eb9dd91544_0, local_t2p_l6083_f2db121a7f_1):
    "Generated function: fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d"
    global _linked_fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d = True
    with state._heap.frame(state, (local_t2p_l6082_eb9dd91544_0, local_t2p_l6083_f2db121a7f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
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
                value_7 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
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
                value_11 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 2
                if value_13:
                    try:
                        value_14 = local_t2p_l6083_f2db121a7f_1.get()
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
                value_18 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 3
                if value_20:
                    try:
                        value_21 = local_t2p_l6083_f2db121a7f_1.get()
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
                value_25 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                value_27 = value_26 == 4
                if value_27:
                    try:
                        value_28 = local_t2p_l6083_f2db121a7f_1.get()
                        if value_28.tag != 4:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = value_29
                        value_31 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(4, (value_30,))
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
                value_32 = local_t2p_l6083_f2db121a7f_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._read_tag_37f69ecb266d05(value_32, _roots.operands[-1])
                value_34 = value_33 == 5
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l6083_f2db121a7f_1.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35.tag != 5:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_37)
                        local_t2p_l6084_6542ec3d64_38 = value_38
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l6084_6542ec3d64_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43(state, value_41)
                        value_43 = value_42 > 100.0
                        if value_43:
                            _stmt_stack.append([])
                            try:
                                value_44 = _Cell("t2p: long Symbol clone diagnostics need native truncation")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_44)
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
                                value_46 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                                _roots.operands[0].append(value_46)
                                return value_46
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
                        value_47 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l6084_6542ec3d64_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4(state, value_48, value_50)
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
            try:
                value_52 = local_t2p_l6083_f2db121a7f_1.get()
                if value_52.tag != 6:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                local_t2p_l6085_731c97c1a5_53 = value_53
                _roots.scopes[-1].append(local_t2p_l6085_731c97c1a5_53)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l6085_731c97c1a5_53
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[9].get() if value_56._addressed & (1 << 9) else value_56._fields[9])
                if value_57:
                    try:
                        value_58 = None
                        try:
                            value_60 = local_t2p_l6082_eb9dd91544_0.get()
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            value_59 = value_61
                        except PortableFault as value_62:
                            value_58 = value_62
                            value_59 = None
                        if value_58 is not None:
                            raise value_58
                        value_59._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_63 = None
                        try:
                            value_65 = local_t2p_l6082_eb9dd91544_0.get()
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_64 = value_66
                        except PortableFault as value_67:
                            value_63 = value_67
                            value_64 = None
                        if value_63 is not None:
                            raise value_63
                        value_64._cell(4).value = "Cannot clone object of unsupported type."
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_68 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_68)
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
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l6082_eb9dd91544_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6085_731c97c1a5_53
                value_73 = -(1.0)
                if not isinstance(value_71, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_71.check(state._heap, value_72, 1, "t2p: invalid weak-table handle")
                value_74 = _roots.keep(value_71.entries.get(id(value_72)))
                if value_74 is None:
                    value_75 = value_73
                else:
                    value_75 = value_74[1]
                value_76 = _roots.keep(value_75)
                local_t2p_l6086_19a00da12e_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l6086_19a00da12e_76
                value_79 = value_78 >= 0.0
                if value_79:
                    try:
                        value_80 = local_t2p_l6086_19a00da12e_76
                        value_81 = value_80
                        value_82 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(5, (value_81,))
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
            try:
                value_83 = local_t2p_l6085_731c97c1a5_53
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[5].get() if value_84._addressed & (1 << 5) else value_84._fields[5])
                value_86 = _storage._copy_798546d244897c(value_85, False)
                local_t2p_l6087_a3c8c87030_86 = _roots.bind(_Cell(value_86))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_88)
                value_90 = _storage._read_tag_798546d244897c(value_88, _stmt_stack[-1])
                value_91 = value_90 == 19
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l6085_731c97c1a5_53
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = state.global_t2p_rt_message_clone_ts_weakMapPrototype_11339d11d0.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_c786f0db78.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("WeakMap")
                        _stmt_stack[-1].append(value_102)
                        value_103 = fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829(state, value_93, value_95, value_98, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_104)
                value_106 = _storage._read_tag_798546d244897c(value_104, _stmt_stack[-1])
                value_107 = value_106 == 20
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l6085_731c97c1a5_53
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = state.global_t2p_rt_message_clone_ts_weakSetPrototype_b1eacc9484.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_841c2dbd44.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("WeakSet")
                        _stmt_stack[-1].append(value_118)
                        value_119 = fn_t2p_rt_message_clone_ts_weakRejection_27_7fafa54829(state, value_109, value_111, value_114, value_117, value_118)
                        _stmt_stack[-1].append(value_119)
                        _roots.operands[0].append(value_119)
                        return value_119
                    except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_120)
                value_122 = _storage._read_tag_798546d244897c(value_120, _stmt_stack[-1])
                value_123 = value_122 == 5
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_125)
                    if value_125.tag != 5:
                        raise PortableFault(1, None)
                    value_126 = value_125.cells[3].get()
                    value_127 = value_126 != ""
                    value_124 = value_127
                value_128 = value_124
                if value_124:
                    value_129 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_129)
                    if value_129.tag != 5:
                        raise PortableFault(1, None)
                    value_130 = value_129.cells[3].get()
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43(state, value_131)
                    value_133 = value_132 <= 100.0
                    value_128 = value_133
                if value_128:
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l6087_a3c8c87030_86.get()
                        _stmt_stack[-1].append(value_136)
                        if value_136.tag != 5:
                            raise PortableFault(1, None)
                        value_137 = value_136.cells[3].get()
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4(state, value_135, value_138)
                        _stmt_stack[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_140)
                value_142 = _storage._read_tag_798546d244897c(value_140, _stmt_stack[-1])
                value_143 = value_142 == 21
                value_144 = value_143
                if value_143:
                    value_145 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_145)
                    if value_145.tag != 21:
                        raise PortableFault(1, None)
                    value_146 = value_145.cells[0].get()
                    _stmt_stack[-1].append(value_146)
                    value_147 = _storage._read_tag_37f69ecb266d05(value_146, _roots.operands[-1])
                    value_148 = value_147 == 5
                    value_144 = value_148
                if value_144:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("[object Symbol]")
                        _stmt_stack[-1].append(value_151)
                        value_152 = fn_t2p_rt_message_clone_ts_reject_1947____9a9bc63de4(state, value_150, value_151)
                        _stmt_stack[-1].append(value_152)
                        _roots.operands[0].append(value_152)
                        return value_152
                    except (_Return, _Thrown) as _stmt_error:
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
                value_153 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_153)
                value_155 = _storage._read_tag_798546d244897c(value_153, _stmt_stack[-1])
                value_156 = value_155 != 0
                value_157 = value_156
                if value_156:
                    value_158 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_158)
                    value_160 = _storage._read_tag_798546d244897c(value_158, _stmt_stack[-1])
                    value_161 = value_160 != 3
                    value_157 = value_161
                value_162 = value_157
                if value_157:
                    value_163 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_163)
                    value_165 = _storage._read_tag_798546d244897c(value_163, _stmt_stack[-1])
                    value_166 = value_165 != 17
                    value_162 = value_166
                value_167 = value_162
                if value_162:
                    value_168 = local_t2p_l6087_a3c8c87030_86.get()
                    _stmt_stack[-1].append(value_168)
                    value_170 = _storage._read_tag_798546d244897c(value_168, _stmt_stack[-1])
                    value_171 = value_170 != 18
                    value_167 = value_171
                if value_167:
                    _stmt_stack.append([])
                    try:
                        value_172 = _Cell("t2p: message cloning needs an independently admitted object serialization protocol")
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_172)
                        _stmt_stack[-1].append(value_173)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_174 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                        _roots.operands[0].append(value_174)
                        return value_174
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
                value_175 = local_t2p_l6082_eb9dd91544_0.get()
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175.get()
                value_177 = (value_176._fields[2].get() if value_176._addressed & (1 << 2) else value_176._fields[2])
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                local_t2p_l6088_c0bfaf3d3a_181 = value_181
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6089_c8d9101957_182 = "ordinary"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_184)
                value_186 = _storage._read_tag_798546d244897c(value_184, _stmt_stack[-1])
                value_187 = value_186 == 3
                if value_187:
                    try:
                        local_t2p_l6089_c8d9101957_182 = "array"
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
                value_188 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_188)
                value_190 = _storage._read_tag_798546d244897c(value_188, _stmt_stack[-1])
                value_191 = value_190 == 17
                if value_191:
                    try:
                        local_t2p_l6089_c8d9101957_182 = "map"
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
                value_192 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_192)
                value_194 = _storage._read_tag_798546d244897c(value_192, _stmt_stack[-1])
                value_195 = value_194 == 18
                if value_195:
                    try:
                        local_t2p_l6089_c8d9101957_182 = "set"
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
                        value_196 = local_t2p_l6089_c8d9101957_182
                        with _roots.heap.scope_context:
                            try:
                                value_197 = _Vector([], 0)
                                local_t2p_l6090_abbbc0fe55_197 = _roots.bind(_Cell(value_197))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_199 = _roots.keep(local_t2p_l6090_abbbc0fe55_197)
                            value_200 = value_199
                        with _roots.heap.scope_context:
                            try:
                                value_201 = _Vector([], 0)
                                local_t2p_l6091_5e83206db4_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l6091_5e83206db4_201)
                            value_204 = value_203
                        value_205 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageNode_97_5144653ef9(value_196, 0.0, False, value_200, value_204))
                        local_t2p_l6092_e282043a72_205 = _roots.bind(_Cell(value_205))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_207 = _roots.keep(local_t2p_l6092_e282043a72_205)
                    value_208 = value_207
                local_t2p_l6093_ac2795d0bb_208 = _roots.bind(_Cell(value_208))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l6082_eb9dd91544_0.get()
                _stmt_stack[-1].append(value_210)
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210.get()
                _stmt_stack[-1].append(value_211)
                value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                _stmt_stack[-1].append(value_212)
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212.get()
                _stmt_stack[-1].append(value_213)
                value_214 = local_t2p_l6093_ac2795d0bb_208.get()
                _stmt_stack[-1].append(value_214)
                value_215 = value_213.capacity
                try:
                    value_213.cells.append(_Cell(value_214))
                    value_216 = len(value_213.cells)
                    value_213.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                    if value_213.capacity != value_215:
                        value_213.owner = object()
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
                value_217 = local_t2p_l6082_eb9dd91544_0.get()
                _stmt_stack[-1].append(value_217)
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _stmt_stack[-1].append(value_218)
                value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                _stmt_stack[-1].append(value_219)
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l6085_731c97c1a5_53
                value_222 = value_220.capacity
                try:
                    value_220.cells.append(_Cell(value_221))
                    value_223 = len(value_220.cells)
                    value_220.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                    if value_220.capacity != value_222:
                        value_220.owner = object()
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
                value_224 = local_t2p_l6082_eb9dd91544_0.get()
                _stmt_stack[-1].append(value_224)
                if value_224 is None:
                    raise PortableFault(1, None)
                value_225 = value_224.get()
                _stmt_stack[-1].append(value_225)
                value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                _stmt_stack[-1].append(value_226)
                value_227 = local_t2p_l6085_731c97c1a5_53
                value_228 = local_t2p_l6088_c0bfaf3d3a_181
                if not isinstance(value_226, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_226.check(state._heap, value_227, 1, "t2p: invalid weak-table handle")
                value_226.set_entry(value_227, value_228)
            except (_Return, _Thrown) as _stmt_error:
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
                value_229 = local_t2p_l6087_a3c8c87030_86.get()
                _stmt_stack[-1].append(value_229)
                value_231 = _storage._read_tag_798546d244897c(value_229, _stmt_stack[-1])
                value_232 = value_231 == 0
                if value_232:
                    _stmt_stack.append([])
                    try:
                        value_233 = local_t2p_l6082_eb9dd91544_0.get()
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l6083_f2db121a7f_1.get()
                        _stmt_stack[-1].append(value_235)
                        value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = local_t2p_l6093_ac2795d0bb_208.get()
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(True)
                        _stmt_stack[-1].append(value_240)
                        value_241 = fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3(state, value_234, value_237, value_239, value_240)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_242 = local_t2p_l6087_a3c8c87030_86.get()
                        _stmt_stack[-1].append(value_242)
                        value_244 = _storage._read_tag_798546d244897c(value_242, _stmt_stack[-1])
                        value_245 = value_244 == 3
                        if value_245:
                            try:
                                value_246 = None
                                try:
                                    value_248 = local_t2p_l6093_ac2795d0bb_208.get()
                                    if value_248 is None:
                                        raise PortableFault(1, None)
                                    value_249 = value_248.get()
                                    value_247 = value_249
                                except PortableFault as value_250:
                                    value_246 = value_250
                                    value_247 = None
                                value_251 = local_t2p_l6087_a3c8c87030_86.get()
                                if value_251.tag != 3:
                                    raise PortableFault(1, None)
                                value_252 = value_251.cells[2].get()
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
                                    value_257 = local_t2p_l6093_ac2795d0bb_208.get()
                                    if value_257 is None:
                                        raise PortableFault(1, None)
                                    value_258 = value_257.get()
                                    value_256 = value_258
                                except PortableFault as value_259:
                                    value_255 = value_259
                                    value_256 = None
                                value_260 = local_t2p_l6087_a3c8c87030_86.get()
                                if value_260.tag != 3:
                                    raise PortableFault(1, None)
                                value_261 = value_260.cells[2].get()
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
                                value_264 = local_t2p_l6093_ac2795d0bb_208.get()
                                _stmt_stack[-1].append(value_264)
                                if value_264 is None:
                                    raise PortableFault(1, None)
                                value_265 = value_264.get()
                                _stmt_stack[-1].append(value_265)
                                value_266 = (value_265._fields[2].get() if value_265._addressed & (1 << 2) else value_265._fields[2])
                                if value_266:
                                    with _roots.heap.statement_context:
                                        def value_267():
                                            nonlocal local_t2p_l6086_19a00da12e_76, local_t2p_l6088_c0bfaf3d3a_181, local_t2p_l6089_c8d9101957_182
                                            try:
                                                local_t2p_l6094_7567dd8217_267 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_269 = local_t2p_l6094_7567dd8217_267
                                                        value_270 = local_t2p_l6093_ac2795d0bb_208.get()
                                                        if value_270 is None:
                                                            raise PortableFault(1, None)
                                                        value_271 = value_270.get()
                                                        value_272 = (value_271._fields[1].get() if value_271._addressed & (1 << 1) else value_271._fields[1])
                                                        value_273 = value_269 < value_272
                                                        value_274 = value_273
                                                        if value_273:
                                                            value_275 = local_t2p_l6082_eb9dd91544_0.get()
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
                                                            value_280 = local_t2p_l6094_7567dd8217_267
                                                            value_281 = local_t2p_l6087_a3c8c87030_86.get()
                                                            _stmt_stack[-1].append(value_281)
                                                            if value_281.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_282 = value_281.cells[0].get()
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
                                                                value_289 = local_t2p_l6087_a3c8c87030_86.get()
                                                                _stmt_stack[-1].append(value_289)
                                                                if value_289.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_290 = value_289.cells[1].get()
                                                                _stmt_stack[-1].append(value_290)
                                                                if value_290 is None:
                                                                    raise PortableFault(1, None)
                                                                value_291 = value_290.get()
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = local_t2p_l6094_7567dd8217_267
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
                                                                        value_296 = local_t2p_l6087_a3c8c87030_86.get()
                                                                        if value_296.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_297 = value_296.cells[0].get()
                                                                        if value_297 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_298 = value_297.get()
                                                                        value_299 = local_t2p_l6094_7567dd8217_267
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
                                                                        value_303 = _storage._copy_37f69ecb266d05(value_302, False)
                                                                        local_t2p_l6095_d50eb45877_303 = value_303
                                                                        _roots.scopes[-1].append(local_t2p_l6095_d50eb45877_303)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_305 = local_t2p_l6093_ac2795d0bb_208.get()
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
                                                                                value_309 = local_t2p_l6094_7567dd8217_267
                                                                                local_t2p_l6096_609bb63cac_309 = value_309
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_311 = local_t2p_l6096_609bb63cac_309
                                                                            value_312 = value_311 == 0.0
                                                                            if value_312:
                                                                                value_313 = "0"
                                                                            else:
                                                                                value_314 = local_t2p_l6096_609bb63cac_309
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
                                                                        value_320 = local_t2p_l6093_ac2795d0bb_208.get()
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
                                                                        value_324 = local_t2p_l6082_eb9dd91544_0.get()
                                                                        _stmt_stack[-1].append(value_324)
                                                                        value_325 = _Cell(value_324)
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = local_t2p_l6095_d50eb45877_303
                                                                        value_327 = _storage._copy_37f69ecb266d05(value_326, False)
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = _Cell(value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d(state, value_325, value_328)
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
                                                            value_332 = local_t2p_l6094_7567dd8217_267
                                                            value_333 = value_332 + 1.0
                                                            local_t2p_l6094_7567dd8217_267 = value_333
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
                                        value_334 = local_t2p_l6082_eb9dd91544_0.get()
                                        _stmt_stack[-1].append(value_334)
                                        if value_334 is None:
                                            raise PortableFault(1, None)
                                        value_335 = value_334.get()
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = (value_335._fields[3].get() if value_335._addressed & (1 << 3) else value_335._fields[3])
                                        value_337 = not (value_336)
                                        if value_337:
                                            def value_338():
                                                nonlocal local_t2p_l6086_19a00da12e_76, local_t2p_l6088_c0bfaf3d3a_181, local_t2p_l6089_c8d9101957_182
                                                _stmt_stack.append([])
                                                try:
                                                    value_339 = local_t2p_l6082_eb9dd91544_0.get()
                                                    _stmt_stack[-1].append(value_339)
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = local_t2p_l6083_f2db121a7f_1.get()
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = _storage._copy_37f69ecb266d05(value_341, False)
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _Cell(value_342)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = local_t2p_l6093_ac2795d0bb_208.get()
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = _Cell(value_344)
                                                    _stmt_stack[-1].append(value_345)
                                                    value_346 = _Cell(False)
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3(state, value_340, value_343, value_345, value_346)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_348 = local_t2p_l6082_eb9dd91544_0.get()
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = local_t2p_l6083_f2db121a7f_1.get()
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _storage._copy_37f69ecb266d05(value_350, False)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = local_t2p_l6093_ac2795d0bb_208.get()
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = _Cell(value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(True)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = fn_t2p_rt_message_clone_ts_properties_3715__ab06987ce3(state, value_349, value_352, value_354, value_355)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_357 = local_t2p_l6087_a3c8c87030_86.get()
                                _stmt_stack[-1].append(value_357)
                                value_359 = _storage._read_tag_798546d244897c(value_357, _stmt_stack[-1])
                                value_360 = value_359 == 17
                                if value_360:
                                    _stmt_stack.append([])
                                    try:
                                        value_361 = local_t2p_l6082_eb9dd91544_0.get()
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = _Cell(value_361)
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = local_t2p_l6087_a3c8c87030_86.get()
                                        _stmt_stack[-1].append(value_363)
                                        if value_363.tag != 17:
                                            raise PortableFault(1, None)
                                        value_364 = value_363.cells[0].get()
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = local_t2p_l6093_ac2795d0bb_208.get()
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = _Cell(value_366)
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = _Cell(True)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = fn_t2p_rt_message_clone_ts_writeEntries_428_87eddaa950(state, value_362, value_365, value_367, value_368)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_370 = local_t2p_l6087_a3c8c87030_86.get()
                                        _stmt_stack[-1].append(value_370)
                                        value_372 = _storage._read_tag_798546d244897c(value_370, _stmt_stack[-1])
                                        value_373 = value_372 == 18
                                        if value_373:
                                            def value_374():
                                                nonlocal local_t2p_l6086_19a00da12e_76, local_t2p_l6088_c0bfaf3d3a_181, local_t2p_l6089_c8d9101957_182
                                                with _roots.heap.statement_context:
                                                    value_375 = local_t2p_l6082_eb9dd91544_0.get()
                                                    _stmt_stack[-1].append(value_375)
                                                    value_376 = _Cell(value_375)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = local_t2p_l6087_a3c8c87030_86.get()
                                                    _stmt_stack[-1].append(value_377)
                                                    if value_377.tag != 18:
                                                        raise PortableFault(1, None)
                                                    value_378 = value_377.cells[0].get()
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = local_t2p_l6093_ac2795d0bb_208.get()
                                                    _stmt_stack[-1].append(value_380)
                                                    value_381 = _Cell(value_380)
                                                    _stmt_stack[-1].append(value_381)
                                                    value_382 = _Cell(False)
                                                    _stmt_stack[-1].append(value_382)
                                                    value_383 = fn_t2p_rt_message_clone_ts_writeEntries_428_87eddaa950(state, value_376, value_379, value_381, value_382)
                                            value_374()
                                        else:
                                            pass
            try:
                value_384 = local_t2p_l6088_c0bfaf3d3a_181
                value_385 = value_384
                value_386 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(5, (value_385,))
                _roots.operands[0].append(value_386)
                return value_386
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

def fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74(state, local_t2p_l6097_ca53349082_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74"
    with state._heap.frame(state, (local_t2p_l6097_ca53349082_0,)) as _roots:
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
                                local_t2p_l6098_3712792727_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l6098_3712792727_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l6099_575e49f4e9_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l6099_575e49f4e9_7)
                            value_10 = value_9
                        value_11 = _roots.keep(Type_t2p_rt_message_clone_ts_Writer_1522____022cba6110(value_2, value_6, value_10, False, ""))
                        local_t2p_l6100_4ba4fe029d_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6100_4ba4fe029d_11)
                    value_14 = value_13
                local_t2p_l6101_7473927bed_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6101_7473927bed_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6101_7473927bed_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6097_ca53349082_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_message_clone_ts_writeValue_4834__745dc10a1d(state, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l6102_1af089d6f2_21 = value_21
                _roots.scopes[-1].append(local_t2p_l6102_1af089d6f2_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l6101_7473927bed_14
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
                                value_26 = local_t2p_l6101_7473927bed_14
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_29 = Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0
                                        _stmt_stack[-1].append(value_29)
                                        def value_30():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_31 = _Vector([], 0)
                                                    local_t2p_l6103_7350777619_31 = _roots.bind(_Cell(value_31))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_33 = _roots.keep(local_t2p_l6103_7350777619_31)
                                                value_34 = value_33
                                            return value_34
                                        value_35 = _roots.keep(value_30())
                                        value_36 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(value_29, value_35))
                                        local_t2p_l6104_59e48dd201_36 = _roots.bind(_Cell(value_36))
                                    value_38 = _roots.keep(local_t2p_l6104_59e48dd201_36)
                                    value_39 = value_38
                                value_40 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7(False, value_39, value_28))
                                local_t2p_l6105_ef1730b1a7_40 = _roots.bind(_Cell(value_40))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_42 = _roots.keep(local_t2p_l6105_ef1730b1a7_40)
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
                                value_44 = local_t2p_l6102_1af089d6f2_21
                                value_45 = _storage._copy_d5b111498268af(value_44, False)
                                value_46 = local_t2p_l6101_7473927bed_14
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                value_49 = Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(value_45, value_48)
                                local_t2p_l6106_d5cad558db_49 = _roots.bind(_Cell(value_49))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l6106_d5cad558db_49)
                            value_52 = value_51
                        value_53 = _roots.keep(Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7(True, value_52, ""))
                        local_t2p_l6107_f745e00cbb_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l6107_f745e00cbb_53)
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

_linked_fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26 = False
def fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26(state, local_t2p_l6108_532e53e20a_0, local_t2p_l6109_7099d6f3b3_1):
    "Generated function: fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26"
    global _linked_fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26 = True
    with state._heap.frame(state, (local_t2p_l6108_532e53e20a_0, local_t2p_l6109_7099d6f3b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6108_532e53e20a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_d5b111498268af(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    try:
                        value_6 = local_t2p_l6109_7099d6f3b3_1.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = local_t2p_l6108_532e53e20a_0.get()
                        if value_8.tag != 5:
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
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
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
                value_14 = local_t2p_l6108_532e53e20a_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_d5b111498268af(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    try:
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                value_18 = local_t2p_l6108_532e53e20a_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_d5b111498268af(value_18, _roots.operands[-1])
                value_20 = value_19 == 1
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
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
                value_22 = local_t2p_l6108_532e53e20a_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_d5b111498268af(value_22, _roots.operands[-1])
                value_24 = value_23 == 2
                if value_24:
                    try:
                        value_25 = local_t2p_l6108_532e53e20a_0.get()
                        if value_25.tag != 2:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_27,))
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
                value_29 = local_t2p_l6108_532e53e20a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._read_tag_d5b111498268af(value_29, _roots.operands[-1])
                value_31 = value_30 == 3
                if value_31:
                    try:
                        value_32 = local_t2p_l6108_532e53e20a_0.get()
                        if value_32.tag != 3:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_34,))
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
            try:
                value_36 = local_t2p_l6108_532e53e20a_0.get()
                if value_36.tag != 4:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_38,))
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

def fn_t2p_rt_message_clone_ts_readEntries_9431_8af6fac876(state, local_t2p_l6110_4d36935e90_0, local_t2p_l6111_7005512955_1, local_t2p_l6112_6a415bfeb4_2, local_t2p_l6113_a071f93d37_3) -> None:
    "Generated function: fn_t2p_rt_message_clone_ts_readEntries_9431_8af6fac876"
    with state._heap.frame(state, (local_t2p_l6110_4d36935e90_0, local_t2p_l6111_7005512955_1, local_t2p_l6112_6a415bfeb4_2, local_t2p_l6113_a071f93d37_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6113_a071f93d37_3.get()
                if value_5:
                    value_6 = 2.0
                else:
                    value_6 = 1.0
                local_t2p_l6114_f6578546c7_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6115_b2ed1e25db_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l6115_b2ed1e25db_7
                            value_10 = local_t2p_l6111_7005512955_1.get()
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
                                    value_19 = local_t2p_l6111_7005512955_1.get()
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
                                    value_23 = local_t2p_l6115_b2ed1e25db_7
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
                                    value_27 = _storage._copy_d5b111498268af(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l6112_6a415bfeb4_2.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26(state, value_28, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l6116_9c3b128a1d_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l6116_9c3b128a1d_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l6110_4d36935e90_0.get()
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
                                    value_37 = local_t2p_l6116_9c3b128a1d_31
                                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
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
                                    value_41 = local_t2p_l6110_4d36935e90_0.get()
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
                                    value_45 = local_t2p_l6113_a071f93d37_3.get()
                                    if value_45:
                                        value_47 = local_t2p_l6111_7005512955_1.get()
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
                                        value_51 = local_t2p_l6115_b2ed1e25db_7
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
                                        value_56 = _storage._copy_d5b111498268af(value_55, False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l6112_6a415bfeb4_2.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26(state, value_57, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_46 = value_60
                                    else:
                                        value_61 = local_t2p_l6116_9c3b128a1d_31
                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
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
                                    value_65 = local_t2p_l6110_4d36935e90_0.get()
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
                                        value_73 = local_t2p_l6110_4d36935e90_0.get()
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        value_72 = value_74
                                    except PortableFault as value_75:
                                        value_71 = value_75
                                        value_72 = None
                                    value_76 = local_t2p_l6110_4d36935e90_0.get()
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
                                value_80 = local_t2p_l6115_b2ed1e25db_7
                                value_81 = local_t2p_l6114_f6578546c7_6
                                value_82 = value_80 + value_81
                                local_t2p_l6115_b2ed1e25db_7 = value_82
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

_linked_fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217 = False
def fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217(state, local_t2p_l6117_4856d3e03c_0):
    "Generated function: fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217"
    global _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217 = True
    with state._heap.frame(state, (local_t2p_l6117_4856d3e03c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l6118_f482bee9db_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l6118_f482bee9db_2)
                    value_5 = value_4
                local_t2p_l6119_742f8aec5d_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6120_ed00767ef4_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l6120_ed00767ef4_6
                            value_9 = local_t2p_l6117_4856d3e03c_0.get()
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
                                    value_18 = local_t2p_l6117_4856d3e03c_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = local_t2p_l6120_ed00767ef4_6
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
                                    local_t2p_l6121_7bb6c8a350_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_27 = local_t2p_l6121_7bb6c8a350_25.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                    value_30 = value_29 == "array"
                                    if value_30:
                                        def value_31():
                                            nonlocal local_t2p_l6120_ed00767ef4_6
                                            try:
                                                value_32 = local_t2p_l6121_7bb6c8a350_25.get()
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                                local_t2p_l6122_da49bb85ec_34 = value_34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l6123_fa7f801491_35 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_37 = local_t2p_l6123_fa7f801491_35
                                                            value_38 = local_t2p_l6121_7bb6c8a350_25.get()
                                                            if value_38 is None:
                                                                raise PortableFault(1, None)
                                                            value_39 = value_38.get()
                                                            value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                            value_41 = value_37 < value_40
                                                            value_42 = value_41
                                                            if value_41:
                                                                value_43 = local_t2p_l6122_da49bb85ec_34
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
                                                                value_45 = local_t2p_l6123_fa7f801491_35
                                                                value_46 = local_t2p_l6121_7bb6c8a350_25.get()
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
                                                                    value_55 = local_t2p_l6121_7bb6c8a350_25.get()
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
                                                                    value_59 = local_t2p_l6123_fa7f801491_35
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
                                                                            value_63 = local_t2p_l6123_fa7f801491_35
                                                                            local_t2p_l6124_7c778c7912_63 = value_63
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_65 = local_t2p_l6124_7c778c7912_63
                                                                        value_66 = value_65 == 0.0
                                                                        if value_66:
                                                                            value_67 = "0"
                                                                        else:
                                                                            value_68 = local_t2p_l6124_7c778c7912_63
                                                                            value_69 = _roots.keep(_t2p_float_text(value_68, 64, "Decimal"))
                                                                            value_67 = value_69
                                                                        value_70 = _roots.keep(value_67)
                                                                    value_71 = "" + value_70
                                                                    value_72 = value_62 != value_71
                                                                    value_54 = value_72
                                                                if value_54:
                                                                    try:
                                                                        local_t2p_l6122_da49bb85ec_34 = False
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
                                                                value_73 = local_t2p_l6123_fa7f801491_35
                                                                value_74 = value_73 + 1.0
                                                                local_t2p_l6123_fa7f801491_35 = value_74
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
                                                value_75 = local_t2p_l6122_da49bb85ec_34
                                                if value_75:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_76 = _Vector([], 0)
                                                                    local_t2p_l6125_c444ae2804_76 = _roots.bind(_Cell(value_76))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_78 = _roots.keep(local_t2p_l6125_c444ae2804_76)
                                                                value_79 = value_78
                                                            local_t2p_l6126_122affdbfb_79 = value_79
                                                            _roots.scopes[-1].append(local_t2p_l6126_122affdbfb_79)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l6127_7d1632a100_80 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_82 = local_t2p_l6127_7d1632a100_80
                                                                        value_83 = local_t2p_l6121_7bb6c8a350_25.get()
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
                                                                            value_88 = local_t2p_l6126_122affdbfb_79
                                                                            if value_88 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_89 = value_88.get()
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                                                            value_93 = local_t2p_l6127_7d1632a100_80
                                                                            value_94 = value_93 + 1.0
                                                                            local_t2p_l6127_7d1632a100_80 = value_94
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
                                                            value_95 = local_t2p_l6119_742f8aec5d_5.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            if value_95 is None:
                                                                raise PortableFault(1, None)
                                                            value_96 = value_95.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = local_t2p_l6126_122affdbfb_79
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_98)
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
                                                        value_102 = local_t2p_l6119_742f8aec5d_5.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        if value_102 is None:
                                                            raise PortableFault(1, None)
                                                        value_103 = value_102.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = local_t2p_l6121_7bb6c8a350_25.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_105 = value_104.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31(state, value_107)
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
                                            nonlocal local_t2p_l6120_ed00767ef4_6
                                            with _roots.heap.statement_context:
                                                value_112 = local_t2p_l6121_7bb6c8a350_25.get()
                                                _stmt_stack[-1].append(value_112)
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                                value_115 = value_114 == "map"
                                                value_116 = value_115
                                                if not value_115:
                                                    value_117 = local_t2p_l6121_7bb6c8a350_25.get()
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
                                                                            local_t2p_l6128_af49d7efe5_121 = _roots.bind(_Cell(value_121))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_123 = _roots.keep(local_t2p_l6128_af49d7efe5_121)
                                                                        value_124 = value_123
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_125 = _Vector([], 0)
                                                                            local_t2p_l6129_90745b1952_125 = _roots.bind(_Cell(value_125))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_127 = _roots.keep(local_t2p_l6129_90745b1952_125)
                                                                        value_128 = value_127
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_129 = _Vector([], 0)
                                                                            local_t2p_l6130_6bbd1b356a_129 = _roots.bind(_Cell(value_129))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_131 = _roots.keep(local_t2p_l6130_6bbd1b356a_129)
                                                                        value_132 = value_131
                                                                    value_133 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(value_124, value_128, value_132, 0.0))
                                                                    local_t2p_l6131_e797520f16_133 = _roots.bind(_Cell(value_133))
                                                                value_135 = _roots.keep(local_t2p_l6131_e797520f16_133)
                                                                value_136 = value_135
                                                            local_t2p_l6132_2e847be85a_136 = value_136
                                                            _roots.scopes[-1].append(local_t2p_l6132_2e847be85a_136)
                                                        with _roots.heap.statement_context:
                                                            value_138 = local_t2p_l6119_742f8aec5d_5.get()
                                                            _stmt_stack[-1].append(value_138)
                                                            if value_138 is None:
                                                                raise PortableFault(1, None)
                                                            value_139 = value_138.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = local_t2p_l6121_7bb6c8a350_25.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                            value_143 = value_142 == "map"
                                                            if value_143:
                                                                value_145 = state.global_t2p_rt_message_clone_ts_mapPrototype_857_4f8206b4eb.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_144 = value_146
                                                            else:
                                                                value_147 = state.global_t2p_rt_message_clone_ts_setPrototype_862_013a8da103.get()
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_144 = value_148
                                                            value_149 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = local_t2p_l6121_7bb6c8a350_25.get()
                                                            _stmt_stack[-1].append(value_150)
                                                            if value_150 is None:
                                                                raise PortableFault(1, None)
                                                            value_151 = value_150.get()
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                                                            value_153 = value_152 == "map"
                                                            if value_153:
                                                                value_155 = local_t2p_l6132_2e847be85a_136
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, [value_156])
                                                                _stmt_stack[-1].append(value_157)
                                                                value_154 = value_157
                                                            else:
                                                                value_158 = local_t2p_l6132_2e847be85a_136
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, [value_159])
                                                                _stmt_stack[-1].append(value_160)
                                                                value_154 = value_160
                                                            value_161 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_149, value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = value_139.capacity
                                                            try:
                                                                value_139.cells.append(_Cell(value_164))
                                                                value_166 = len(value_139.cells)
                                                                value_139.capacity = value_165 if value_166 <= value_165 else max(value_166, max(1, value_165 * 2))
                                                                if value_139.capacity != value_165:
                                                                    value_139.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_167 = local_t2p_l6119_742f8aec5d_5.get()
                                                        _stmt_stack[-1].append(value_167)
                                                        if value_167 is None:
                                                            raise PortableFault(1, None)
                                                        value_168 = value_167.get()
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = value_168.capacity
                                                        try:
                                                            value_168.cells.append(_Cell(value_169))
                                                            value_171 = len(value_168.cells)
                                                            value_168.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                                            if value_168.capacity != value_170:
                                                                value_168.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                        value_111()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_172 = local_t2p_l6120_ed00767ef4_6
                                value_173 = value_172 + 1.0
                                local_t2p_l6120_ed00767ef4_6 = value_173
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
                    local_t2p_l6133_f25b126621_173 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_175 = local_t2p_l6133_f25b126621_173
                            value_176 = local_t2p_l6117_4856d3e03c_0.get()
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_178 = (value_177._fields[1].get() if value_177._addressed & (1 << 1) else value_177._fields[1])
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            value_180 = len(value_179.cells)
                            value_181 = int(value_180) & ((1 << 64) - 1)
                            value_182 = float(value_181)
                            value_183 = value_175 < value_182
                            value_184 = value_183
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_184:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_185 = local_t2p_l6117_4856d3e03c_0.get()
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
                                    if value_187 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_187.get()
                                    value_189 = local_t2p_l6133_f25b126621_173
                                    value_190 = value_189
                                    if math.isnan(value_190):
                                        value_190 = 0
                                    elif math.isinf(value_190):
                                        value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                                    else:
                                        value_190 = int(value_190)
                                    value_191 = int(value_190) & ((1 << 64) - 1)
                                    if value_191 < 0 or value_191 >= len(value_188.cells):
                                        raise PortableFault(1, None)
                                    value_192 = value_188.cells[value_191].get()
                                    local_t2p_l6134_0ea9d4dae4_192 = _roots.bind(_Cell(value_192))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_194 = local_t2p_l6119_742f8aec5d_5.get()
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    value_196 = local_t2p_l6133_f25b126621_173
                                    value_197 = value_196
                                    if math.isnan(value_197):
                                        value_197 = 0
                                    elif math.isinf(value_197):
                                        value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                    else:
                                        value_197 = int(value_197)
                                    value_198 = int(value_197) & ((1 << 64) - 1)
                                    if value_198 < 0 or value_198 >= len(value_195.cells):
                                        raise PortableFault(1, None)
                                    value_199 = value_195.cells[value_198].get()
                                    value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                                    local_t2p_l6135_be89ff6d00_200 = _roots.bind(_Cell(value_200))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_202 = local_t2p_l6135_be89ff6d00_200.get()
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _storage._read_tag_37f69ecb266d05(value_202, _roots.operands[-1])
                                    value_204 = value_203 != 6
                                    if value_204:
                                        def value_205():
                                            nonlocal local_t2p_l6133_f25b126621_173
                                            _stmt_stack.append([])
                                            try:
                                                value_206 = _Cell("t2p: invalid private message allocation")
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_206)
                                                _stmt_stack[-1].append(value_207)
                                                _roots.operands[0].append(value_207)
                                                return (value_207,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_205()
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
                                    value_208 = local_t2p_l6135_be89ff6d00_200.get()
                                    if value_208.tag != 6:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    if value_209 is None:
                                        raise PortableFault(1, None)
                                    value_210 = value_209.get()
                                    value_211 = (value_210._fields[5].get() if value_210._addressed & (1 << 5) else value_210._fields[5])
                                    value_212 = _storage._copy_798546d244897c(value_211, False)
                                    local_t2p_l6136_8839ec73ae_212 = _roots.bind(_Cell(value_212))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_214 = local_t2p_l6136_8839ec73ae_212.get()
                                    _stmt_stack[-1].append(value_214)
                                    value_216 = _storage._read_tag_798546d244897c(value_214, _stmt_stack[-1])
                                    value_217 = value_216 == 17
                                    if value_217:
                                        def value_218():
                                            nonlocal local_t2p_l6133_f25b126621_173
                                            _stmt_stack.append([])
                                            try:
                                                value_219 = local_t2p_l6136_8839ec73ae_212.get()
                                                _stmt_stack[-1].append(value_219)
                                                if value_219.tag != 17:
                                                    raise PortableFault(1, None)
                                                value_220 = value_219.cells[0].get()
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = _Cell(value_220)
                                                _stmt_stack[-1].append(value_221)
                                                value_222 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                _stmt_stack[-1].append(value_222)
                                                value_223 = _Cell(value_222)
                                                _stmt_stack[-1].append(value_223)
                                                value_224 = local_t2p_l6119_742f8aec5d_5.get()
                                                _stmt_stack[-1].append(value_224)
                                                value_225 = _Cell(value_224)
                                                _stmt_stack[-1].append(value_225)
                                                value_226 = _Cell(True)
                                                _stmt_stack[-1].append(value_226)
                                                value_227 = fn_t2p_rt_message_clone_ts_readEntries_9431_8af6fac876(state, value_221, value_223, value_225, value_226)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_218()
                                    else:
                                        def value_228():
                                            nonlocal local_t2p_l6133_f25b126621_173
                                            with _roots.heap.statement_context:
                                                value_229 = local_t2p_l6136_8839ec73ae_212.get()
                                                _stmt_stack[-1].append(value_229)
                                                value_231 = _storage._read_tag_798546d244897c(value_229, _stmt_stack[-1])
                                                value_232 = value_231 == 18
                                                if value_232:
                                                    with _roots.heap.statement_context:
                                                        value_233 = local_t2p_l6136_8839ec73ae_212.get()
                                                        _stmt_stack[-1].append(value_233)
                                                        if value_233.tag != 18:
                                                            raise PortableFault(1, None)
                                                        value_234 = value_233.cells[0].get()
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell(value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = local_t2p_l6119_742f8aec5d_5.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = _Cell(False)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = fn_t2p_rt_message_clone_ts_readEntries_9431_8af6fac876(state, value_235, value_237, value_239, value_240)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l6137_30bde66d63_241 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_243 = local_t2p_l6137_30bde66d63_241
                                                                    value_244 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                                    if value_244 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_245 = value_244.get()
                                                                    value_246 = (value_245._fields[3].get() if value_245._addressed & (1 << 3) else value_245._fields[3])
                                                                    if value_246 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_247 = value_246.get()
                                                                    value_248 = len(value_247.cells)
                                                                    value_249 = int(value_248) & ((1 << 64) - 1)
                                                                    value_250 = float(value_249)
                                                                    value_251 = value_243 < value_250
                                                                    value_252 = value_251
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_252:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_253 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                                            _stmt_stack[-1].append(value_253)
                                                                            if value_253 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_254 = value_253.get()
                                                                            _stmt_stack[-1].append(value_254)
                                                                            value_255 = (value_254._fields[4].get() if value_254._addressed & (1 << 4) else value_254._fields[4])
                                                                            _stmt_stack[-1].append(value_255)
                                                                            if value_255 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_256 = value_255.get()
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = local_t2p_l6137_30bde66d63_241
                                                                            value_258 = value_257
                                                                            if math.isnan(value_258):
                                                                                value_258 = 0
                                                                            elif math.isinf(value_258):
                                                                                value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                                                                            else:
                                                                                value_258 = int(value_258)
                                                                            value_259 = int(value_258) & ((1 << 64) - 1)
                                                                            if value_259 < 0 or value_259 >= len(value_256.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_260 = value_256.cells[value_259].get()
                                                                            _stmt_stack[-1].append(value_260)
                                                                            value_261 = _storage._copy_d5b111498268af(value_260, False)
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = _Cell(value_261)
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = local_t2p_l6119_742f8aec5d_5.get()
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = _Cell(value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26(state, value_262, value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            local_t2p_l6138_726edc6a14_265 = value_265
                                                                            _roots.scopes[-1].append(local_t2p_l6138_726edc6a14_265)
                                                                        with _roots.heap.statement_context:
                                                                            value_267 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                                            _stmt_stack[-1].append(value_267)
                                                                            if value_267 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_268 = value_267.get()
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = (value_268._fields[3].get() if value_268._addressed & (1 << 3) else value_268._fields[3])
                                                                            _stmt_stack[-1].append(value_269)
                                                                            if value_269 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_270 = value_269.get()
                                                                            _stmt_stack[-1].append(value_270)
                                                                            value_271 = local_t2p_l6137_30bde66d63_241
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
                                                                            value_275 = _Cell(value_274)
                                                                            _stmt_stack[-1].append(value_275)
                                                                            value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_275)
                                                                            local_t2p_l6139_496764b635_276 = value_276
                                                                        with _roots.heap.statement_context:
                                                                            value_278 = local_t2p_l6136_8839ec73ae_212.get()
                                                                            _stmt_stack[-1].append(value_278)
                                                                            value_280 = _storage._read_tag_798546d244897c(value_278, _stmt_stack[-1])
                                                                            value_281 = value_280 == 3
                                                                            value_282 = value_281
                                                                            if value_281:
                                                                                value_283 = local_t2p_l6139_496764b635_276
                                                                                value_284 = value_283 >= 0.0
                                                                                value_282 = value_284
                                                                            if value_282:
                                                                                with _roots.heap.statement_context:
                                                                                    value_285 = local_t2p_l6135_be89ff6d00_200.get()
                                                                                    _stmt_stack[-1].append(value_285)
                                                                                    value_286 = _storage._copy_37f69ecb266d05(value_285, False)
                                                                                    _stmt_stack[-1].append(value_286)
                                                                                    value_287 = _Cell(value_286)
                                                                                    _stmt_stack[-1].append(value_287)
                                                                                    value_288 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                                                    _stmt_stack[-1].append(value_288)
                                                                                    if value_288 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_289 = value_288.get()
                                                                                    _stmt_stack[-1].append(value_289)
                                                                                    value_290 = (value_289._fields[3].get() if value_289._addressed & (1 << 3) else value_289._fields[3])
                                                                                    _stmt_stack[-1].append(value_290)
                                                                                    if value_290 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_291 = value_290.get()
                                                                                    _stmt_stack[-1].append(value_291)
                                                                                    value_292 = local_t2p_l6137_30bde66d63_241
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
                                                                                    value_296 = _Cell(value_295)
                                                                                    _stmt_stack[-1].append(value_296)
                                                                                    value_297 = local_t2p_l6138_726edc6a14_265
                                                                                    value_298 = _storage._copy_37f69ecb266d05(value_297, False)
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    value_299 = _Cell(value_298)
                                                                                    _stmt_stack[-1].append(value_299)
                                                                                    value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_287, value_296, value_299)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_301 = local_t2p_l6135_be89ff6d00_200.get()
                                                                                    _stmt_stack[-1].append(value_301)
                                                                                    if value_301.tag != 6:
                                                                                        raise PortableFault(1, None)
                                                                                    value_302 = value_301._read(0)
                                                                                    _stmt_stack[-1].append(value_302)
                                                                                    value_303 = _Cell(value_302)
                                                                                    _stmt_stack[-1].append(value_303)
                                                                                    value_304 = local_t2p_l6134_0ea9d4dae4_192.get()
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    if value_304 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_305 = value_304.get()
                                                                                    _stmt_stack[-1].append(value_305)
                                                                                    value_306 = (value_305._fields[3].get() if value_305._addressed & (1 << 3) else value_305._fields[3])
                                                                                    _stmt_stack[-1].append(value_306)
                                                                                    if value_306 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_307 = value_306.get()
                                                                                    _stmt_stack[-1].append(value_307)
                                                                                    value_308 = local_t2p_l6137_30bde66d63_241
                                                                                    value_309 = value_308
                                                                                    if math.isnan(value_309):
                                                                                        value_309 = 0
                                                                                    elif math.isinf(value_309):
                                                                                        value_309 = ((1 << 64) - 1) if value_309 > 0 else 0
                                                                                    else:
                                                                                        value_309 = int(value_309)
                                                                                    value_310 = int(value_309) & ((1 << 64) - 1)
                                                                                    if value_310 < 0 or value_310 >= len(value_307.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_311 = value_307.cells[value_310].get()
                                                                                    value_312 = _Cell(value_311)
                                                                                    _stmt_stack[-1].append(value_312)
                                                                                    value_313 = local_t2p_l6138_726edc6a14_265
                                                                                    value_314 = _storage._copy_37f69ecb266d05(value_313, False)
                                                                                    _stmt_stack[-1].append(value_314)
                                                                                    value_315 = _Cell(value_314)
                                                                                    _stmt_stack[-1].append(value_315)
                                                                                    value_316 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_316)
                                                                                    value_317 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_317)
                                                                                    value_318 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_318)
                                                                                    value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_303, value_312, value_315, value_316, value_317, value_318)
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_320 = local_t2p_l6137_30bde66d63_241
                                                                        value_321 = value_320 + 1.0
                                                                        local_t2p_l6137_30bde66d63_241 = value_321
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                        value_228()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_322 = local_t2p_l6133_f25b126621_173
                                value_323 = value_322 + 1.0
                                local_t2p_l6133_f25b126621_173 = value_323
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
                value_324 = local_t2p_l6117_4856d3e03c_0.get()
                _stmt_stack[-1].append(value_324)
                if value_324 is None:
                    raise PortableFault(1, None)
                value_325 = value_324.get()
                _stmt_stack[-1].append(value_325)
                value_326 = (value_325._fields[0].get() if value_325._addressed & (1 << 0) else value_325._fields[0])
                _stmt_stack[-1].append(value_326)
                value_327 = _storage._copy_d5b111498268af(value_326, False)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = local_t2p_l6119_742f8aec5d_5.get()
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = fn_t2p_rt_message_clone_ts_readValue_8973___51de66aa26(state, value_328, value_330)
                _stmt_stack[-1].append(value_331)
                _roots.operands[0].append(value_331)
                return value_331
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a = False
def fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a(state):
    "Generated function: fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a"
    global _linked_fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsMapClass_219185____48d820a83e(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_2, value_3)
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

_linked_fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045 = False
def fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045(state):
    "Generated function: fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045"
    global _linked_fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_2, value_3)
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

_linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165 = False
def fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20 = False
def fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf(state)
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

_linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec = False
def fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec"
    global _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakMapConstruct_c786f0db78.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._copy_37f69ecb266d05(value_1, False)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("prototype")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_3, value_4)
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

_linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d = False
def fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d(state):
    "Generated function: fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d"
    global _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_message_clone_ts_weakSetConstruct_841c2dbd44.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._copy_37f69ecb266d05(value_1, False)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("prototype")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_3, value_4)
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

_linked_fn_t2p_rt_message_clone_ts_baseToString_889_be560af359 = False
def fn_t2p_rt_message_clone_ts_baseToString_889_be560af359(state):
    "Generated function: fn_t2p_rt_message_clone_ts_baseToString_889_be560af359"
    global _linked_fn_t2p_rt_message_clone_ts_baseToString_889_be560af359, unit_232313f05355, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_message_clone_ts_baseToString_889_be560af359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_message_clone_ts_baseToString_889_be560af359 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_1ba4f22ff2(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_1ba4f22ff2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_mapPrototype_857_8c4d7eba1a(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_9370291308(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_9370291308"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_setPrototype_862_f799564045(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_5017740b10(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_5017740b10"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakMapConstruct_606c129165(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_a1a3f3fcaf(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_a1a3f3fcaf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakSetConstruct_efa725cb20(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4e55977a59(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4e55977a59"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakMapPrototype_f65d9800ec(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_3dd28878b1(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_3dd28878b1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_weakSetPrototype_27a0a0430d(state)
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

def fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4fa50747e6(state):
    "Generated function: fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4fa50747e6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_message_clone_ts_baseToString_889_be560af359(state)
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
