# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_json_ts_JsonState_992____5f92c373b6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636613733366636653566373437335f733461373336663665353337343631373436353566333933393332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_pos_7160f86880(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_json_ts_JsonWriter_10208____8f17b09646(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636613733366636653566373437335f733461373336663665353737323639373436353732356633313330333233303338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_out_762069bc07(self):
        return self._cell(0)

    @property
    def _slot_indent_7f113a182c(self):
        return self._cell(1)

    @property
    def _slot_gap_54d5dbf012(self):
        return self._cell(2)

    @property
    def _slot_replacer_40ae9502c2(self):
        return self._cell(3)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(4)

    @property
    def _slot_hasKeys_26b47f1f02(self):
        return self._cell(5)

    @property
    def _slot_stack_6ee08e6eb3(self):
        return self._cell(6)

    @property
    def _slot_stackKeys_3e38d43381(self):
        return self._cell(7)

def fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, local_t2p_l6844_c32c7366e1_0, local_t2p_l6845_2aa9ada94a_1, local_t2p_l6846_5f9d776ff1_2) -> str:
    "Generated function: fn_t2p_rt_json_ts_text_1065____3ba047ed28"
    with state._heap.frame(state, (local_t2p_l6844_c32c7366e1_0, local_t2p_l6845_2aa9ada94a_1, local_t2p_l6846_5f9d776ff1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6844_c32c7366e1_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6845_2aa9ada94a_1.get()
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = local_t2p_l6846_5f9d776ff1_2.get()
                value_12 = value_11
                if math.isnan(value_12):
                    value_12 = 0
                elif math.isinf(value_12):
                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                else:
                    value_12 = int(value_12)
                value_13 = int(value_12) & ((1 << 64) - 1)
                if value_10 < 0 or value_13 < value_10 or value_13 > len(value_7.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_14 = _roots.keep(bytearray())
                for value_15 in range(value_10, value_13):
                    value_16 = _roots.keep(value_7.cells[value_15].get())
                    if not (0 <= value_16 <= 65535) or int(value_16) != value_16:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_17 = int(value_16)
                    value_14.append(value_17 & 255)
                    value_14.append(value_17 >> 8)
                try:
                    value_18 = value_14.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_json_ts_isJsonSpace_1183____5839dbc260(state, local_t2p_l6847_d4cb0b0844_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isJsonSpace_1183____5839dbc260"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6847_d4cb0b0844_0.get()
            value_3 = value_2 == 32.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6847_d4cb0b0844_0.get()
                value_6 = value_5 == 9.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6847_d4cb0b0844_0.get()
                value_9 = value_8 == 10.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6847_d4cb0b0844_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6847_d4cb0b0844_0, _leaf_result))

def fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, local_t2p_l6848_fe46c7a976_0) -> None:
    "Generated function: fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346"
    with state._heap.frame(state, (local_t2p_l6848_fe46c7a976_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l6848_fe46c7a976_0.get()
                        _stmt_stack[-1].append(value_2)
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                        value_5 = local_t2p_l6848_fe46c7a976_0.get()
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
                        value_13 = value_12
                        if value_12:
                            value_14 = local_t2p_l6848_fe46c7a976_0.get()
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
                            value_18 = local_t2p_l6848_fe46c7a976_0.get()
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
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = fn_t2p_rt_json_ts_isJsonSpace_1183____5839dbc260(state, value_24)
                            value_13 = value_25
                        value_26 = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_26:
                        break
                    try:
                        try:
                            value_27 = None
                            try:
                                value_29 = local_t2p_l6848_fe46c7a976_0.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_28 = value_30
                            except PortableFault as value_31:
                                value_27 = value_31
                                value_28 = None
                            value_32 = local_t2p_l6848_fe46c7a976_0.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            value_35 = value_34 + 1.0
                            if value_27 is not None:
                                raise value_27
                            value_28._cell(1).value = value_35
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_json_ts_location_1479____d883c2d88c(state, local_t2p_l6849_4a55a1f446_0, local_t2p_l6850_4eb19e63ca_1) -> str:
    "Generated function: fn_t2p_rt_json_ts_location_1479____d883c2d88c"
    with state._heap.frame(state, (local_t2p_l6849_4a55a1f446_0, local_t2p_l6850_4eb19e63ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6851_650b3bd10b_2 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6852_0b1d09b7a6_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6853_422f8b7709_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l6853_422f8b7709_4
                            value_7 = local_t2p_l6850_4eb19e63ca_1.get()
                            value_8 = value_6 < value_7
                            value_9 = value_8
                            if value_8:
                                value_10 = local_t2p_l6853_422f8b7709_4
                                value_11 = local_t2p_l6849_4a55a1f446_0.get()
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                value_15 = len(value_14.cells)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                value_17 = float(value_16)
                                value_18 = value_10 < value_17
                                value_9 = value_18
                            value_19 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            try:
                                value_20 = local_t2p_l6849_4a55a1f446_0.get()
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = local_t2p_l6853_422f8b7709_4
                                value_25 = value_24
                                if math.isnan(value_25):
                                    value_25 = 0
                                elif math.isinf(value_25):
                                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                else:
                                    value_25 = int(value_25)
                                value_26 = int(value_25) & ((1 << 64) - 1)
                                if value_26 < 0 or value_26 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_27 = value_23.cells[value_26].get()
                                local_t2p_l6854_977c4b5eed_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l6854_977c4b5eed_27
                                value_30 = value_29 == 13.0
                                value_31 = value_30
                                if value_30:
                                    value_32 = local_t2p_l6853_422f8b7709_4
                                    value_33 = value_32 + 1.0
                                    value_34 = local_t2p_l6850_4eb19e63ca_1.get()
                                    value_35 = value_33 < value_34
                                    value_31 = value_35
                                value_36 = value_31
                                if value_31:
                                    value_37 = local_t2p_l6849_4a55a1f446_0.get()
                                    _stmt_stack[-1].append(value_37)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l6853_422f8b7709_4
                                    value_42 = value_41 + 1.0
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_40.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_40.cells[value_44].get()
                                    value_46 = value_45 == 10.0
                                    value_36 = value_46
                                if value_36:
                                    try:
                                        value_47 = local_t2p_l6853_422f8b7709_4
                                        value_48 = value_47 + 1.0
                                        local_t2p_l6853_422f8b7709_4 = value_48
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
                                value_49 = local_t2p_l6854_977c4b5eed_27
                                value_50 = value_49 == 13.0
                                value_51 = value_50
                                if not value_50:
                                    value_52 = local_t2p_l6854_977c4b5eed_27
                                    value_53 = value_52 == 10.0
                                    value_51 = value_53
                                if value_51:
                                    try:
                                        value_54 = local_t2p_l6851_650b3bd10b_2
                                        value_55 = value_54 + 1.0
                                        local_t2p_l6851_650b3bd10b_2 = value_55
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_56 = local_t2p_l6853_422f8b7709_4
                                        value_57 = value_56 + 1.0
                                        local_t2p_l6852_0b1d09b7a6_3 = value_57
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
                                value_58 = local_t2p_l6853_422f8b7709_4
                                value_59 = value_58 + 1.0
                                local_t2p_l6853_422f8b7709_4 = value_59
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
                with _roots.heap.scope_context:
                    try:
                        value_60 = local_t2p_l6851_650b3bd10b_2
                        local_t2p_l6855_b4459d1b30_60 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l6855_b4459d1b30_60
                    value_63 = value_62 == 0.0
                    if value_63:
                        value_64 = "0"
                    else:
                        value_65 = local_t2p_l6855_b4459d1b30_60
                        value_66 = _roots.keep(_t2p_float_text(value_65, 64, "Decimal"))
                        value_64 = value_66
                    value_67 = _roots.keep(value_64)
                value_68 = "(line " + value_67
                value_69 = value_68 + " column "
                with _roots.heap.scope_context:
                    try:
                        value_70 = local_t2p_l6850_4eb19e63ca_1.get()
                        value_71 = local_t2p_l6852_0b1d09b7a6_3
                        value_72 = value_70 - value_71
                        value_73 = value_72 + 1.0
                        local_t2p_l6856_5c000134b8_73 = value_73
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l6856_5c000134b8_73
                    value_76 = value_75 == 0.0
                    if value_76:
                        value_77 = "0"
                    else:
                        value_78 = local_t2p_l6856_5c000134b8_73
                        value_79 = _roots.keep(_t2p_float_text(value_78, 64, "Decimal"))
                        value_77 = value_79
                    value_80 = _roots.keep(value_77)
                value_81 = value_69 + value_80
                value_82 = value_81 + ")"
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

_linked_fn_t2p_rt_json_ts_fail_1862____51296ed0f8 = False
def fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, local_t2p_l6857_6be4b83921_0):
    "Generated function: fn_t2p_rt_json_ts_fail_1862____51296ed0f8"
    global _linked_fn_t2p_rt_json_ts_fail_1862____51296ed0f8, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_json_ts_fail_1862____51296ed0f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_json_ts_fail_1862____51296ed0f8 = True
    with state._heap.frame(state, (local_t2p_l6857_6be4b83921_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l6857_6be4b83921_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
                _stmt_stack[-1].append(value_8)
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

def fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, local_t2p_l6858_75ef1eec5f_0, local_t2p_l6859_30f5a11ef5_1, local_t2p_l6860_ff414e7be3_2):
    "Generated function: fn_t2p_rt_json_ts_failPos_2057____19165e4728"
    with state._heap.frame(state, (local_t2p_l6858_75ef1eec5f_0, local_t2p_l6859_30f5a11ef5_1, local_t2p_l6860_ff414e7be3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6859_30f5a11ef5_1.get()
                value_5 = "" + value_4
                value_6 = value_5 + " in JSON at position "
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l6860_ff414e7be3_2.get()
                        local_t2p_l6861_ae56a6d3d8_7 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l6861_ae56a6d3d8_7
                    value_10 = value_9 == 0.0
                    if value_10:
                        value_11 = "0"
                    else:
                        value_12 = local_t2p_l6861_ae56a6d3d8_7
                        value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                        value_11 = value_13
                    value_14 = _roots.keep(value_11)
                value_15 = value_6 + value_14
                value_16 = value_15 + " "
                value_17 = local_t2p_l6858_75ef1eec5f_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6860_ff414e7be3_2.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_json_ts_location_1479____d883c2d88c(state, value_18, value_20)
                value_22 = value_16 + value_21
                value_23 = value_22 + ""
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_24)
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

def fn_t2p_rt_json_ts_isSpecialSource_2203____496f96ed60(state, local_t2p_l6862_049693bd2f_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isSpecialSource_2203____496f96ed60"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6862_049693bd2f_0.get()
            value_3 = value_2 == "undefined"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6862_049693bd2f_0.get()
                value_6 = value_5 == "NaN"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6862_049693bd2f_0.get()
                value_9 = value_8 == "Infinity"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6862_049693bd2f_0.get()
                value_12 = value_11 == "[object Object]"
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6862_049693bd2f_0, _leaf_result))

def fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, local_t2p_l6863_d04c00a4e6_0, local_t2p_l6864_4371ae1702_1, local_t2p_l6865_fae74069cf_2):
    "Generated function: fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f"
    with state._heap.frame(state, (local_t2p_l6863_d04c00a4e6_0, local_t2p_l6864_4371ae1702_1, local_t2p_l6865_fae74069cf_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6865_fae74069cf_2.get()
                value_5 = value_4 == "after JSON"
                if value_5:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l6864_4371ae1702_1.get()
                                local_t2p_l6866_a640483569_6 = value_6
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = local_t2p_l6866_a640483569_6
                            value_9 = value_8 == 0.0
                            if value_9:
                                value_10 = "0"
                            else:
                                value_11 = local_t2p_l6866_a640483569_6
                                value_12 = _roots.keep(_t2p_float_text(value_11, 64, "Decimal"))
                                value_10 = value_12
                            value_13 = _roots.keep(value_10)
                        value_14 = "Unexpected non-whitespace character after JSON at position " + value_13
                        value_15 = value_14 + " "
                        value_16 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6864_4371ae1702_1.get()
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = fn_t2p_rt_json_ts_location_1479____d883c2d88c(state, value_17, value_19)
                        value_21 = value_15 + value_20
                        value_22 = value_21 + ""
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_23)
                        _stmt_stack[-1].append(value_24)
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
                value_25 = local_t2p_l6865_fae74069cf_2.get()
                value_26 = value_25 != ""
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l6865_fae74069cf_2.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l6864_4371ae1702_1.get()
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_28, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l6864_4371ae1702_1.get()
                value_35 = local_t2p_l6863_d04c00a4e6_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = len(value_38.cells)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = float(value_40)
                value_42 = value_34 >= value_41
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("Unexpected end of JSON input")
                        _stmt_stack[-1].append(value_43)
                        value_44 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l6863_d04c00a4e6_0.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = local_t2p_l6864_4371ae1702_1.get()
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
                local_t2p_l6867_b71aa2c55e_52 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l6867_b71aa2c55e_52
                value_55 = value_54 == 34.0
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("Unexpected string")
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l6864_4371ae1702_1.get()
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_57, value_58, value_60)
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
                value_62 = local_t2p_l6867_b71aa2c55e_52
                value_63 = value_62 == 45.0
                value_64 = value_63
                if not value_63:
                    value_65 = local_t2p_l6867_b71aa2c55e_52
                    value_66 = value_65 >= 48.0
                    value_67 = value_66
                    if value_66:
                        value_68 = local_t2p_l6867_b71aa2c55e_52
                        value_69 = value_68 <= 57.0
                        value_67 = value_69
                    value_64 = value_67
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("Unexpected number")
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l6864_4371ae1702_1.get()
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_71, value_72, value_74)
                        _stmt_stack[-1].append(value_75)
                        _roots.operands[0].append(value_75)
                        return value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l6863_d04c00a4e6_0.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = fn_t2p_rt_json_ts_isSpecialSource_2203____496f96ed60(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_81)
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                        value_84 = "\"" + value_83
                        value_85 = value_84 + "\" is not valid JSON"
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        _roots.operands[0].append(value_87)
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l6863_d04c00a4e6_0.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l6864_4371ae1702_1.get()
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l6864_4371ae1702_1.get()
                value_93 = value_92 + 1.0
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, value_89, value_91, value_94)
                local_t2p_l6868_bd134ac26d_95 = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l6863_d04c00a4e6_0.get()
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                value_101 = len(value_100.cells)
                value_102 = int(value_101) & ((1 << 64) - 1)
                value_103 = float(value_102)
                local_t2p_l6869_9fa1138ca1_103 = value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l6869_9fa1138ca1_103
                value_106 = value_105 <= 21.0
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l6868_bd134ac26d_95
                        value_108 = "Unexpected token '" + value_107
                        value_109 = value_108 + "', \""
                        value_110 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_110)
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
                        value_113 = value_109 + value_112
                        value_114 = value_113 + "\" is not valid JSON"
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_115)
                        _stmt_stack[-1].append(value_116)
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
                value_117 = local_t2p_l6864_4371ae1702_1.get()
                value_118 = value_117 < 10.0
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l6868_bd134ac26d_95
                        value_120 = "Unexpected token '" + value_119
                        value_121 = value_120 + "', \""
                        value_122 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(0.0)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l6864_4371ae1702_1.get()
                        value_126 = value_125 + 10.0
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, value_123, value_124, value_127)
                        value_129 = value_121 + value_128
                        value_130 = value_129 + "\"... is not valid JSON"
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_131)
                        _stmt_stack[-1].append(value_132)
                        _roots.operands[0].append(value_132)
                        return value_132
                    except (_Return, _Thrown) as _stmt_error:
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
                value_133 = local_t2p_l6864_4371ae1702_1.get()
                value_134 = local_t2p_l6869_9fa1138ca1_103
                value_135 = value_134 - 10.0
                value_136 = value_133 < value_135
                if value_136:
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l6868_bd134ac26d_95
                        value_138 = "Unexpected token '" + value_137
                        value_139 = value_138 + "', ...\""
                        value_140 = local_t2p_l6863_d04c00a4e6_0.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l6864_4371ae1702_1.get()
                        value_143 = value_142 - 10.0
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l6864_4371ae1702_1.get()
                        value_146 = value_145 + 10.0
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, value_141, value_144, value_147)
                        value_149 = value_139 + value_148
                        value_150 = value_149 + "\"... is not valid JSON"
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_151)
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
                value_153 = local_t2p_l6868_bd134ac26d_95
                value_154 = "Unexpected token '" + value_153
                value_155 = value_154 + "', ...\""
                value_156 = local_t2p_l6863_d04c00a4e6_0.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l6864_4371ae1702_1.get()
                value_159 = value_158 - 10.0
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l6869_9fa1138ca1_103
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, value_157, value_160, value_162)
                value_164 = value_155 + value_163
                value_165 = value_164 + "\" is not valid JSON"
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_166)
                _stmt_stack[-1].append(value_167)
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

def fn_t2p_rt_json_ts_at_3543____fab65275ef(state, local_t2p_l6870_a6bfa773f8_0, local_t2p_l6871_30e6b50404_1) -> bool:
    "Generated function: fn_t2p_rt_json_ts_at_3543____fab65275ef"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l6870_a6bfa773f8_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = local_t2p_l6870_a6bfa773f8_0.get()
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
            if value_13:
                value_15 = local_t2p_l6870_a6bfa773f8_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = local_t2p_l6870_a6bfa773f8_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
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
                value_25 = local_t2p_l6871_30e6b50404_1.get()
                value_26 = value_24 == value_25
                value_14 = value_26
            _leaf_result = value_14
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6870_a6bfa773f8_0, local_t2p_l6871_30e6b50404_1, _leaf_result))

def fn_t2p_rt_json_ts_literal_3655____a2ec10924d(state, local_t2p_l6872_ef08b3e76a_0, local_t2p_l6873_faea520b1a_1, local_t2p_l6874_093cd58b12_2):
    "Generated function: fn_t2p_rt_json_ts_literal_3655____a2ec10924d"
    with state._heap.frame(state, (local_t2p_l6872_ef08b3e76a_0, local_t2p_l6873_faea520b1a_1, local_t2p_l6874_093cd58b12_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l6873_faea520b1a_1.get()
                        value_5 = value_4.encode('utf-16-le')
                        def value_6(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_7 = value_6(value_5)
                        local_t2p_l6875_56b59789bc_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l6875_56b59789bc_7)
                    value_10 = value_9
                local_t2p_l6876_a18496cc25_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6876_a18496cc25_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6877_0dfc253d02_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l6877_0dfc253d02_11
                            value_14 = local_t2p_l6876_a18496cc25_10
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l6872_ef08b3e76a_0.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                value_24 = local_t2p_l6872_ef08b3e76a_0.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = len(value_27.cells)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                value_30 = float(value_29)
                                value_31 = value_23 >= value_30
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l6872_ef08b3e76a_0.get()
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
                                    value_37 = local_t2p_l6872_ef08b3e76a_0.get()
                                    _stmt_stack[-1].append(value_37)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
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
                                    value_43 = local_t2p_l6876_a18496cc25_10
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l6877_0dfc253d02_11
                                    value_46 = value_45
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    value_49 = value_42 != value_48
                                    value_32 = value_49
                                if value_32:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l6872_ef08b3e76a_0.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l6872_ef08b3e76a_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_51, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        _roots.operands[0].append(value_57)
                                        return value_57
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
                                value_58 = None
                                try:
                                    value_60 = local_t2p_l6872_ef08b3e76a_0.get()
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    value_59 = value_61
                                except PortableFault as value_62:
                                    value_58 = value_62
                                    value_59 = None
                                value_63 = local_t2p_l6872_ef08b3e76a_0.get()
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                                value_66 = value_65 + 1.0
                                if value_58 is not None:
                                    raise value_58
                                value_59._cell(1).value = value_66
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
                                value_67 = local_t2p_l6877_0dfc253d02_11
                                value_68 = value_67 + 1.0
                                local_t2p_l6877_0dfc253d02_11 = value_68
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
                value_69 = local_t2p_l6874_093cd58b12_2.get()
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[0].append(value_70)
                return value_70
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

def fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, local_t2p_l6878_83334cf74f_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6878_83334cf74f_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l6878_83334cf74f_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6878_83334cf74f_0, _leaf_result))

_linked_fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e = False
def fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e(state, local_t2p_l6879_4eee3bd5b5_0):
    "Generated function: fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e"
    global _linked_fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e = True
    with state._heap.frame(state, (local_t2p_l6879_4eee3bd5b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l6879_4eee3bd5b5_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                local_t2p_l6880_f1efe11b72_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(45.0)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_7, value_8)
                if value_9:
                    try:
                        value_10 = None
                        try:
                            value_12 = local_t2p_l6879_4eee3bd5b5_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_11 = value_13
                        except PortableFault as value_14:
                            value_10 = value_14
                            value_11 = None
                        value_15 = local_t2p_l6879_4eee3bd5b5_0.get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                        value_18 = value_17 + 1.0
                        if value_10 is not None:
                            raise value_10
                        value_11._cell(1).value = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        value_22 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = len(value_25.cells)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        value_28 = float(value_27)
                        value_29 = value_21 >= value_28
                        value_30 = value_29
                        if not value_29:
                            value_31 = local_t2p_l6879_4eee3bd5b5_0.get()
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
                            value_35 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                            value_38 = value_37
                            if math.isnan(value_38):
                                value_38 = 0
                            elif math.isinf(value_38):
                                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                            else:
                                value_38 = int(value_38)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            if value_39 < 0 or value_39 >= len(value_34.cells):
                                raise PortableFault(1, None)
                            value_40 = value_34.cells[value_39].get()
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_41)
                            value_43 = not (value_42)
                            value_30 = value_43
                        if value_30:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("No number after minus sign")
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_45, value_46, value_50)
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
                value_52 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(48.0)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_53, value_54)
                if value_55:
                    try:
                        value_56 = None
                        try:
                            value_58 = local_t2p_l6879_4eee3bd5b5_0.get()
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            value_57 = value_59
                        except PortableFault as value_60:
                            value_56 = value_60
                            value_57 = None
                        value_61 = local_t2p_l6879_4eee3bd5b5_0.get()
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                        value_64 = value_63 + 1.0
                        if value_56 is not None:
                            raise value_56
                        value_57._cell(1).value = value_64
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                        value_68 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = len(value_71.cells)
                        value_73 = int(value_72) & ((1 << 64) - 1)
                        value_74 = float(value_73)
                        value_75 = value_67 < value_74
                        value_76 = value_75
                        if value_75:
                            value_77 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_77)
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                            _stmt_stack[-1].append(value_79)
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_81)
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                            value_84 = value_83
                            if math.isnan(value_84):
                                value_84 = 0
                            elif math.isinf(value_84):
                                value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                            else:
                                value_84 = int(value_84)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            if value_85 < 0 or value_85 >= len(value_80.cells):
                                raise PortableFault(1, None)
                            value_86 = value_80.cells[value_85].get()
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_87)
                            value_76 = value_88
                        if value_76:
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell("Unexpected number")
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_92)
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_90, value_91, value_95)
                                _stmt_stack[-1].append(value_96)
                                _roots.operands[0].append(value_96)
                                return value_96
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                value_100 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_100)
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                _stmt_stack[-1].append(value_102)
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = len(value_103.cells)
                                value_105 = int(value_104) & ((1 << 64) - 1)
                                value_106 = float(value_105)
                                value_107 = value_99 < value_106
                                value_108 = value_107
                                if value_107:
                                    value_109 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_109)
                                    if value_109 is None:
                                        raise PortableFault(1, None)
                                    value_110 = value_109.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                                    _stmt_stack[-1].append(value_111)
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_113)
                                    if value_113 is None:
                                        raise PortableFault(1, None)
                                    value_114 = value_113.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                    value_116 = value_115
                                    if math.isnan(value_116):
                                        value_116 = 0
                                    elif math.isinf(value_116):
                                        value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                                    else:
                                        value_116 = int(value_116)
                                    value_117 = int(value_116) & ((1 << 64) - 1)
                                    if value_117 < 0 or value_117 >= len(value_112.cells):
                                        raise PortableFault(1, None)
                                    value_118 = value_112.cells[value_117].get()
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_119)
                                    value_108 = value_120
                                value_121 = value_108
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_121:
                                break
                            try:
                                try:
                                    value_122 = None
                                    try:
                                        value_124 = local_t2p_l6879_4eee3bd5b5_0.get()
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        value_123 = value_125
                                    except PortableFault as value_126:
                                        value_122 = value_126
                                        value_123 = None
                                    value_127 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                    value_130 = value_129 + 1.0
                                    if value_122 is not None:
                                        raise value_122
                                    value_123._cell(1).value = value_130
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(46.0)
                _stmt_stack[-1].append(value_133)
                value_134 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_132, value_133)
                if value_134:
                    try:
                        value_135 = None
                        try:
                            value_137 = local_t2p_l6879_4eee3bd5b5_0.get()
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137.get()
                            value_136 = value_138
                        except PortableFault as value_139:
                            value_135 = value_139
                            value_136 = None
                        value_140 = local_t2p_l6879_4eee3bd5b5_0.get()
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        value_142 = (value_141._fields[1].get() if value_141._addressed & (1 << 1) else value_141._fields[1])
                        value_143 = value_142 + 1.0
                        if value_135 is not None:
                            raise value_135
                        value_136._cell(1).value = value_143
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_144)
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                        value_147 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_147)
                        if value_147 is None:
                            raise PortableFault(1, None)
                        value_148 = value_147.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                        _stmt_stack[-1].append(value_149)
                        if value_149 is None:
                            raise PortableFault(1, None)
                        value_150 = value_149.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = len(value_150.cells)
                        value_152 = int(value_151) & ((1 << 64) - 1)
                        value_153 = float(value_152)
                        value_154 = value_146 >= value_153
                        value_155 = value_154
                        if not value_154:
                            value_156 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_156)
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = (value_157._fields[0].get() if value_157._addressed & (1 << 0) else value_157._fields[0])
                            _stmt_stack[-1].append(value_158)
                            if value_158 is None:
                                raise PortableFault(1, None)
                            value_159 = value_158.get()
                            _stmt_stack[-1].append(value_159)
                            value_160 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_160)
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = (value_161._fields[1].get() if value_161._addressed & (1 << 1) else value_161._fields[1])
                            value_163 = value_162
                            if math.isnan(value_163):
                                value_163 = 0
                            elif math.isinf(value_163):
                                value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                            else:
                                value_163 = int(value_163)
                            value_164 = int(value_163) & ((1 << 64) - 1)
                            if value_164 < 0 or value_164 >= len(value_159.cells):
                                raise PortableFault(1, None)
                            value_165 = value_159.cells[value_164].get()
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_166)
                            value_168 = not (value_167)
                            value_155 = value_168
                        if value_155:
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell("Unterminated fractional number")
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_172)
                                if value_172 is None:
                                    raise PortableFault(1, None)
                                value_173 = value_172.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = (value_173._fields[1].get() if value_173._addressed & (1 << 1) else value_173._fields[1])
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_170, value_171, value_175)
                                _stmt_stack[-1].append(value_176)
                                _roots.operands[0].append(value_176)
                                return value_176
                            except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_177)
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                value_180 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _stmt_stack[-1].append(value_181)
                                value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                                _stmt_stack[-1].append(value_182)
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182.get()
                                _stmt_stack[-1].append(value_183)
                                value_184 = len(value_183.cells)
                                value_185 = int(value_184) & ((1 << 64) - 1)
                                value_186 = float(value_185)
                                value_187 = value_179 < value_186
                                value_188 = value_187
                                if value_187:
                                    value_189 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_189)
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                    _stmt_stack[-1].append(value_191)
                                    if value_191 is None:
                                        raise PortableFault(1, None)
                                    value_192 = value_191.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_193)
                                    if value_193 is None:
                                        raise PortableFault(1, None)
                                    value_194 = value_193.get()
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                                    value_196 = value_195
                                    if math.isnan(value_196):
                                        value_196 = 0
                                    elif math.isinf(value_196):
                                        value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                    else:
                                        value_196 = int(value_196)
                                    value_197 = int(value_196) & ((1 << 64) - 1)
                                    if value_197 < 0 or value_197 >= len(value_192.cells):
                                        raise PortableFault(1, None)
                                    value_198 = value_192.cells[value_197].get()
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_199)
                                    value_188 = value_200
                                value_201 = value_188
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_201:
                                break
                            try:
                                try:
                                    value_202 = None
                                    try:
                                        value_204 = local_t2p_l6879_4eee3bd5b5_0.get()
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_203 = value_205
                                    except PortableFault as value_206:
                                        value_202 = value_206
                                        value_203 = None
                                    value_207 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    if value_207 is None:
                                        raise PortableFault(1, None)
                                    value_208 = value_207.get()
                                    value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                                    value_210 = value_209 + 1.0
                                    if value_202 is not None:
                                        raise value_202
                                    value_203._cell(1).value = value_210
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
                value_211 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(101.0)
                _stmt_stack[-1].append(value_213)
                value_214 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_212, value_213)
                value_215 = value_214
                if not value_214:
                    value_216 = local_t2p_l6879_4eee3bd5b5_0.get()
                    _stmt_stack[-1].append(value_216)
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = _Cell(69.0)
                    _stmt_stack[-1].append(value_218)
                    value_219 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_217, value_218)
                    value_215 = value_219
                if value_215:
                    try:
                        value_220 = None
                        try:
                            value_222 = local_t2p_l6879_4eee3bd5b5_0.get()
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222.get()
                            value_221 = value_223
                        except PortableFault as value_224:
                            value_220 = value_224
                            value_221 = None
                        value_225 = local_t2p_l6879_4eee3bd5b5_0.get()
                        if value_225 is None:
                            raise PortableFault(1, None)
                        value_226 = value_225.get()
                        value_227 = (value_226._fields[1].get() if value_226._addressed & (1 << 1) else value_226._fields[1])
                        value_228 = value_227 + 1.0
                        if value_220 is not None:
                            raise value_220
                        value_221._cell(1).value = value_228
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(43.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_230, value_231)
                        value_233 = value_232
                        if not value_232:
                            value_234 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(45.0)
                            _stmt_stack[-1].append(value_236)
                            value_237 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_235, value_236)
                            value_233 = value_237
                        if value_233:
                            try:
                                value_238 = None
                                try:
                                    value_240 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    if value_240 is None:
                                        raise PortableFault(1, None)
                                    value_241 = value_240.get()
                                    value_239 = value_241
                                except PortableFault as value_242:
                                    value_238 = value_242
                                    value_239 = None
                                value_243 = local_t2p_l6879_4eee3bd5b5_0.get()
                                if value_243 is None:
                                    raise PortableFault(1, None)
                                value_244 = value_243.get()
                                value_245 = (value_244._fields[1].get() if value_244._addressed & (1 << 1) else value_244._fields[1])
                                value_246 = value_245 + 1.0
                                if value_238 is not None:
                                    raise value_238
                                value_239._cell(1).value = value_246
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
                        value_247 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_247)
                        if value_247 is None:
                            raise PortableFault(1, None)
                        value_248 = value_247.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = (value_248._fields[1].get() if value_248._addressed & (1 << 1) else value_248._fields[1])
                        value_250 = local_t2p_l6879_4eee3bd5b5_0.get()
                        _stmt_stack[-1].append(value_250)
                        if value_250 is None:
                            raise PortableFault(1, None)
                        value_251 = value_250.get()
                        _stmt_stack[-1].append(value_251)
                        value_252 = (value_251._fields[0].get() if value_251._addressed & (1 << 0) else value_251._fields[0])
                        _stmt_stack[-1].append(value_252)
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = len(value_253.cells)
                        value_255 = int(value_254) & ((1 << 64) - 1)
                        value_256 = float(value_255)
                        value_257 = value_249 >= value_256
                        value_258 = value_257
                        if not value_257:
                            value_259 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_259)
                            if value_259 is None:
                                raise PortableFault(1, None)
                            value_260 = value_259.get()
                            _stmt_stack[-1].append(value_260)
                            value_261 = (value_260._fields[0].get() if value_260._addressed & (1 << 0) else value_260._fields[0])
                            _stmt_stack[-1].append(value_261)
                            if value_261 is None:
                                raise PortableFault(1, None)
                            value_262 = value_261.get()
                            _stmt_stack[-1].append(value_262)
                            value_263 = local_t2p_l6879_4eee3bd5b5_0.get()
                            _stmt_stack[-1].append(value_263)
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263.get()
                            _stmt_stack[-1].append(value_264)
                            value_265 = (value_264._fields[1].get() if value_264._addressed & (1 << 1) else value_264._fields[1])
                            value_266 = value_265
                            if math.isnan(value_266):
                                value_266 = 0
                            elif math.isinf(value_266):
                                value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                            else:
                                value_266 = int(value_266)
                            value_267 = int(value_266) & ((1 << 64) - 1)
                            if value_267 < 0 or value_267 >= len(value_262.cells):
                                raise PortableFault(1, None)
                            value_268 = value_262.cells[value_267].get()
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_269)
                            value_271 = not (value_270)
                            value_258 = value_271
                        if value_258:
                            _stmt_stack.append([])
                            try:
                                value_272 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell("Exponent part is missing a number")
                                _stmt_stack[-1].append(value_274)
                                value_275 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_275)
                                if value_275 is None:
                                    raise PortableFault(1, None)
                                value_276 = value_275.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_273, value_274, value_278)
                                _stmt_stack[-1].append(value_279)
                                _roots.operands[0].append(value_279)
                                return value_279
                            except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_280 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_280)
                                if value_280 is None:
                                    raise PortableFault(1, None)
                                value_281 = value_280.get()
                                _stmt_stack[-1].append(value_281)
                                value_282 = (value_281._fields[1].get() if value_281._addressed & (1 << 1) else value_281._fields[1])
                                value_283 = local_t2p_l6879_4eee3bd5b5_0.get()
                                _stmt_stack[-1].append(value_283)
                                if value_283 is None:
                                    raise PortableFault(1, None)
                                value_284 = value_283.get()
                                _stmt_stack[-1].append(value_284)
                                value_285 = (value_284._fields[0].get() if value_284._addressed & (1 << 0) else value_284._fields[0])
                                _stmt_stack[-1].append(value_285)
                                if value_285 is None:
                                    raise PortableFault(1, None)
                                value_286 = value_285.get()
                                _stmt_stack[-1].append(value_286)
                                value_287 = len(value_286.cells)
                                value_288 = int(value_287) & ((1 << 64) - 1)
                                value_289 = float(value_288)
                                value_290 = value_282 < value_289
                                value_291 = value_290
                                if value_290:
                                    value_292 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_292)
                                    if value_292 is None:
                                        raise PortableFault(1, None)
                                    value_293 = value_292.get()
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = (value_293._fields[0].get() if value_293._addressed & (1 << 0) else value_293._fields[0])
                                    _stmt_stack[-1].append(value_294)
                                    if value_294 is None:
                                        raise PortableFault(1, None)
                                    value_295 = value_294.get()
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    _stmt_stack[-1].append(value_296)
                                    if value_296 is None:
                                        raise PortableFault(1, None)
                                    value_297 = value_296.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = (value_297._fields[1].get() if value_297._addressed & (1 << 1) else value_297._fields[1])
                                    value_299 = value_298
                                    if math.isnan(value_299):
                                        value_299 = 0
                                    elif math.isinf(value_299):
                                        value_299 = ((1 << 64) - 1) if value_299 > 0 else 0
                                    else:
                                        value_299 = int(value_299)
                                    value_300 = int(value_299) & ((1 << 64) - 1)
                                    if value_300 < 0 or value_300 >= len(value_295.cells):
                                        raise PortableFault(1, None)
                                    value_301 = value_295.cells[value_300].get()
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_302)
                                    value_291 = value_303
                                value_304 = value_291
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_304:
                                break
                            try:
                                try:
                                    value_305 = None
                                    try:
                                        value_307 = local_t2p_l6879_4eee3bd5b5_0.get()
                                        if value_307 is None:
                                            raise PortableFault(1, None)
                                        value_308 = value_307.get()
                                        value_306 = value_308
                                    except PortableFault as value_309:
                                        value_305 = value_309
                                        value_306 = None
                                    value_310 = local_t2p_l6879_4eee3bd5b5_0.get()
                                    if value_310 is None:
                                        raise PortableFault(1, None)
                                    value_311 = value_310.get()
                                    value_312 = (value_311._fields[1].get() if value_311._addressed & (1 << 1) else value_311._fields[1])
                                    value_313 = value_312 + 1.0
                                    if value_305 is not None:
                                        raise value_305
                                    value_306._cell(1).value = value_313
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
                value_314 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = local_t2p_l6880_f1efe11b72_4
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = local_t2p_l6879_4eee3bd5b5_0.get()
                _stmt_stack[-1].append(value_318)
                if value_318 is None:
                    raise PortableFault(1, None)
                value_319 = value_318.get()
                _stmt_stack[-1].append(value_319)
                value_320 = (value_319._fields[1].get() if value_319._addressed & (1 << 1) else value_319._fields[1])
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = fn_t2p_rt_json_ts_text_1065____3ba047ed28(state, value_315, value_317, value_321)
                if not _t2p_decimal_literal(value_322):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_323 = float(value_322)
                value_324 = value_323
                value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_324,))
                _stmt_stack[-1].append(value_325)
                _roots.operands[0].append(value_325)
                return value_325
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_json_ts_hexValue_5155____50d91715c8(state, local_t2p_l6881_1792e28af6_0) -> float:
    "Generated function: fn_t2p_rt_json_ts_hexValue_5155____50d91715c8"
    with state._heap.frame(state, (local_t2p_l6881_1792e28af6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6881_1792e28af6_0.get()
                value_3 = value_2 >= 48.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l6881_1792e28af6_0.get()
                    value_6 = value_5 <= 57.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l6881_1792e28af6_0.get()
                        value_8 = value_7 - 48.0
                        return value_8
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
                value_9 = local_t2p_l6881_1792e28af6_0.get()
                value_10 = value_9 >= 97.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l6881_1792e28af6_0.get()
                    value_13 = value_12 <= 102.0
                    value_11 = value_13
                if value_11:
                    try:
                        value_14 = local_t2p_l6881_1792e28af6_0.get()
                        value_15 = value_14 - 97.0
                        value_16 = value_15 + 10.0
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
                value_17 = local_t2p_l6881_1792e28af6_0.get()
                value_18 = value_17 >= 65.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l6881_1792e28af6_0.get()
                    value_21 = value_20 <= 70.0
                    value_19 = value_21
                if value_19:
                    try:
                        value_22 = local_t2p_l6881_1792e28af6_0.get()
                        value_23 = value_22 - 65.0
                        value_24 = value_23 + 10.0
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
            try:
                value_25 = -(1.0)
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

def fn_t2p_rt_json_ts_parseString_5412____561a577b72(state, local_t2p_l6882_e892afafe4_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_parseString_5412____561a577b72"
    with state._heap.frame(state, (local_t2p_l6882_e892afafe4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6882_e892afafe4_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l6882_e892afafe4_0.get()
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
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l6883_5885cfe14f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6883_5885cfe14f_11)
                    value_14 = value_13
                local_t2p_l6884_2287cc802a_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l6882_e892afafe4_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                value_20 = local_t2p_l6882_e892afafe4_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = len(value_23.cells)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_19 >= value_26
                                if value_27:
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell("Unterminated string")
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_29, value_30, value_34)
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
                                    try:
                                        return ""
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
                                value_36 = local_t2p_l6882_e892afafe4_0.get()
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                value_40 = local_t2p_l6882_e892afafe4_0.get()
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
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
                                local_t2p_l6885_24c2d71962_45 = value_45
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l6885_24c2d71962_45
                                value_48 = value_47 == 34.0
                                if value_48:
                                    try:
                                        value_49 = None
                                        try:
                                            value_51 = local_t2p_l6882_e892afafe4_0.get()
                                            if value_51 is None:
                                                raise PortableFault(1, None)
                                            value_52 = value_51.get()
                                            value_50 = value_52
                                        except PortableFault as value_53:
                                            value_49 = value_53
                                            value_50 = None
                                        value_54 = local_t2p_l6882_e892afafe4_0.get()
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                        value_57 = value_56 + 1.0
                                        if value_49 is not None:
                                            raise value_49
                                        value_50._cell(1).value = value_57
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l6884_2287cc802a_14.get()
                                        _stmt_stack[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = 0.0
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        value_62 = local_t2p_l6884_2287cc802a_14.get()
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = len(value_63.cells)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        value_66 = float(value_65)
                                        value_67 = value_66
                                        if math.isnan(value_67):
                                            value_67 = 0
                                        elif math.isinf(value_67):
                                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                        else:
                                            value_67 = int(value_67)
                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_68 < value_61 or value_68 > len(value_59.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_69 = _roots.keep(bytearray())
                                        for value_70 in range(value_61, value_68):
                                            value_71 = _roots.keep(value_59.cells[value_70].get())
                                            if not (0 <= value_71 <= 65535) or int(value_71) != value_71:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_72 = int(value_71)
                                            value_69.append(value_72 & 255)
                                            value_69.append(value_72 >> 8)
                                        try:
                                            value_73 = value_69.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        return value_73
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l6885_24c2d71962_45
                                value_75 = value_74 < 32.0
                                if value_75:
                                    _stmt_stack.append([])
                                    try:
                                        value_76 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell("Bad control character in string literal")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_77, value_78, value_82)
                                        _stmt_stack[-1].append(value_83)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        return ""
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
                                value_84 = local_t2p_l6885_24c2d71962_45
                                value_85 = value_84 != 92.0
                                if value_85:
                                    _stmt_stack.append([])
                                    try:
                                        value_86 = local_t2p_l6884_2287cc802a_14.get()
                                        _stmt_stack[-1].append(value_86)
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l6885_24c2d71962_45
                                        value_89 = value_87.capacity
                                        try:
                                            value_87.cells.append(_Cell(value_88))
                                            value_90 = len(value_87.cells)
                                            value_87.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                                            if value_87.capacity != value_89:
                                                value_87.owner = object()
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
                                        value_91 = None
                                        try:
                                            value_93 = local_t2p_l6882_e892afafe4_0.get()
                                            if value_93 is None:
                                                raise PortableFault(1, None)
                                            value_94 = value_93.get()
                                            value_92 = value_94
                                        except PortableFault as value_95:
                                            value_91 = value_95
                                            value_92 = None
                                        value_96 = local_t2p_l6882_e892afafe4_0.get()
                                        if value_96 is None:
                                            raise PortableFault(1, None)
                                        value_97 = value_96.get()
                                        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                                        value_99 = value_98 + 1.0
                                        if value_91 is not None:
                                            raise value_91
                                        value_92._cell(1).value = value_99
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_100 = None
                                try:
                                    value_102 = local_t2p_l6882_e892afafe4_0.get()
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    value_101 = value_103
                                except PortableFault as value_104:
                                    value_100 = value_104
                                    value_101 = None
                                value_105 = local_t2p_l6882_e892afafe4_0.get()
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                value_108 = value_107 + 1.0
                                if value_100 is not None:
                                    raise value_100
                                value_101._cell(1).value = value_108
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l6882_e892afafe4_0.get()
                                _stmt_stack[-1].append(value_109)
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                                value_112 = local_t2p_l6882_e892afafe4_0.get()
                                _stmt_stack[-1].append(value_112)
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                _stmt_stack[-1].append(value_114)
                                if value_114 is None:
                                    raise PortableFault(1, None)
                                value_115 = value_114.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = len(value_115.cells)
                                value_117 = int(value_116) & ((1 << 64) - 1)
                                value_118 = float(value_117)
                                value_119 = value_111 >= value_118
                                if value_119:
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell("Unterminated string")
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l6882_e892afafe4_0.get()
                                        _stmt_stack[-1].append(value_123)
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = (value_124._fields[1].get() if value_124._addressed & (1 << 1) else value_124._fields[1])
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_121, value_122, value_126)
                                        _stmt_stack[-1].append(value_127)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        return ""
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
                                value_128 = local_t2p_l6882_e892afafe4_0.get()
                                if value_128 is None:
                                    raise PortableFault(1, None)
                                value_129 = value_128.get()
                                value_130 = (value_129._fields[0].get() if value_129._addressed & (1 << 0) else value_129._fields[0])
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130.get()
                                value_132 = local_t2p_l6882_e892afafe4_0.get()
                                if value_132 is None:
                                    raise PortableFault(1, None)
                                value_133 = value_132.get()
                                value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                                value_135 = value_134
                                if math.isnan(value_135):
                                    value_135 = 0
                                elif math.isinf(value_135):
                                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                else:
                                    value_135 = int(value_135)
                                value_136 = int(value_135) & ((1 << 64) - 1)
                                if value_136 < 0 or value_136 >= len(value_131.cells):
                                    raise PortableFault(1, None)
                                value_137 = value_131.cells[value_136].get()
                                local_t2p_l6886_24d78009fb_137 = value_137
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_139 = local_t2p_l6886_24d78009fb_137
                                value_140 = value_139 == 34.0
                                value_141 = value_140
                                if not value_140:
                                    value_142 = local_t2p_l6886_24d78009fb_137
                                    value_143 = value_142 == 92.0
                                    value_141 = value_143
                                value_144 = value_141
                                if not value_141:
                                    value_145 = local_t2p_l6886_24d78009fb_137
                                    value_146 = value_145 == 47.0
                                    value_144 = value_146
                                if value_144:
                                    _stmt_stack.append([])
                                    try:
                                        value_147 = local_t2p_l6884_2287cc802a_14.get()
                                        _stmt_stack[-1].append(value_147)
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l6886_24d78009fb_137
                                        value_150 = value_148.capacity
                                        try:
                                            value_148.cells.append(_Cell(value_149))
                                            value_151 = len(value_148.cells)
                                            value_148.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                                            if value_148.capacity != value_150:
                                                value_148.owner = object()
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
                                    with _roots.heap.statement_context:
                                        value_152 = local_t2p_l6886_24d78009fb_137
                                        value_153 = value_152 == 98.0
                                        if value_153:
                                            def value_154():
                                                nonlocal local_t2p_l6885_24c2d71962_45, local_t2p_l6886_24d78009fb_137
                                                with _roots.heap.statement_context:
                                                    value_155 = local_t2p_l6884_2287cc802a_14.get()
                                                    _stmt_stack[-1].append(value_155)
                                                    if value_155 is None:
                                                        raise PortableFault(1, None)
                                                    value_156 = value_155.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = value_156.capacity
                                                    try:
                                                        value_156.cells.append(_Cell(8.0))
                                                        value_158 = len(value_156.cells)
                                                        value_156.capacity = value_157 if value_158 <= value_157 else max(value_158, max(1, value_157 * 2))
                                                        if value_156.capacity != value_157:
                                                            value_156.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_154()
                                        else:
                                            def value_159():
                                                nonlocal local_t2p_l6885_24c2d71962_45, local_t2p_l6886_24d78009fb_137
                                                with _roots.heap.statement_context:
                                                    value_160 = local_t2p_l6886_24d78009fb_137
                                                    value_161 = value_160 == 102.0
                                                    if value_161:
                                                        with _roots.heap.statement_context:
                                                            value_162 = local_t2p_l6884_2287cc802a_14.get()
                                                            _stmt_stack[-1].append(value_162)
                                                            if value_162 is None:
                                                                raise PortableFault(1, None)
                                                            value_163 = value_162.get()
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = value_163.capacity
                                                            try:
                                                                value_163.cells.append(_Cell(12.0))
                                                                value_165 = len(value_163.cells)
                                                                value_163.capacity = value_164 if value_165 <= value_164 else max(value_165, max(1, value_164 * 2))
                                                                if value_163.capacity != value_164:
                                                                    value_163.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_166 = local_t2p_l6886_24d78009fb_137
                                                            value_167 = value_166 == 110.0
                                                            if value_167:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l6884_2287cc802a_14.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    if value_168 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_169 = value_168.get()
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = value_169.capacity
                                                                    try:
                                                                        value_169.cells.append(_Cell(10.0))
                                                                        value_171 = len(value_169.cells)
                                                                        value_169.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                                                        if value_169.capacity != value_170:
                                                                            value_169.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_172 = local_t2p_l6886_24d78009fb_137
                                                                    value_173 = value_172 == 114.0
                                                                    if value_173:
                                                                        with _roots.heap.statement_context:
                                                                            value_174 = local_t2p_l6884_2287cc802a_14.get()
                                                                            _stmt_stack[-1].append(value_174)
                                                                            if value_174 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_175 = value_174.get()
                                                                            _stmt_stack[-1].append(value_175)
                                                                            value_176 = value_175.capacity
                                                                            try:
                                                                                value_175.cells.append(_Cell(13.0))
                                                                                value_177 = len(value_175.cells)
                                                                                value_175.capacity = value_176 if value_177 <= value_176 else max(value_177, max(1, value_176 * 2))
                                                                                if value_175.capacity != value_176:
                                                                                    value_175.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_178 = local_t2p_l6886_24d78009fb_137
                                                                            value_179 = value_178 == 116.0
                                                                            if value_179:
                                                                                with _roots.heap.statement_context:
                                                                                    value_180 = local_t2p_l6884_2287cc802a_14.get()
                                                                                    _stmt_stack[-1].append(value_180)
                                                                                    if value_180 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_181 = value_180.get()
                                                                                    _stmt_stack[-1].append(value_181)
                                                                                    value_182 = value_181.capacity
                                                                                    try:
                                                                                        value_181.cells.append(_Cell(9.0))
                                                                                        value_183 = len(value_181.cells)
                                                                                        value_181.capacity = value_182 if value_183 <= value_182 else max(value_183, max(1, value_182 * 2))
                                                                                        if value_181.capacity != value_182:
                                                                                            value_181.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_184 = local_t2p_l6886_24d78009fb_137
                                                                                    value_185 = value_184 == 117.0
                                                                                    if value_185:
                                                                                        def value_186():
                                                                                            nonlocal local_t2p_l6885_24c2d71962_45, local_t2p_l6886_24d78009fb_137
                                                                                            try:
                                                                                                local_t2p_l6887_730c0214f9_186 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                try:
                                                                                                    local_t2p_l6888_b91ea132c7_187 = 1.0
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    while True:
                                                                                                        try:
                                                                                                            value_189 = local_t2p_l6888_b91ea132c7_187
                                                                                                            value_190 = value_189 <= 4.0
                                                                                                            value_191 = value_190
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        if not value_191:
                                                                                                            break
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_192 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                _stmt_stack[-1].append(value_192)
                                                                                                                if value_192 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_193 = value_192.get()
                                                                                                                _stmt_stack[-1].append(value_193)
                                                                                                                value_194 = (value_193._fields[1].get() if value_193._addressed & (1 << 1) else value_193._fields[1])
                                                                                                                value_195 = local_t2p_l6888_b91ea132c7_187
                                                                                                                value_196 = value_194 + value_195
                                                                                                                value_197 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                _stmt_stack[-1].append(value_197)
                                                                                                                if value_197 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_198 = value_197.get()
                                                                                                                _stmt_stack[-1].append(value_198)
                                                                                                                value_199 = (value_198._fields[0].get() if value_198._addressed & (1 << 0) else value_198._fields[0])
                                                                                                                _stmt_stack[-1].append(value_199)
                                                                                                                if value_199 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_200 = value_199.get()
                                                                                                                _stmt_stack[-1].append(value_200)
                                                                                                                value_201 = len(value_200.cells)
                                                                                                                value_202 = int(value_201) & ((1 << 64) - 1)
                                                                                                                value_203 = float(value_202)
                                                                                                                value_204 = value_196 < value_203
                                                                                                                if value_204:
                                                                                                                    value_206 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                    _stmt_stack[-1].append(value_206)
                                                                                                                    if value_206 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_207 = value_206.get()
                                                                                                                    _stmt_stack[-1].append(value_207)
                                                                                                                    value_208 = (value_207._fields[0].get() if value_207._addressed & (1 << 0) else value_207._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_208)
                                                                                                                    if value_208 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_209 = value_208.get()
                                                                                                                    _stmt_stack[-1].append(value_209)
                                                                                                                    value_210 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                    _stmt_stack[-1].append(value_210)
                                                                                                                    if value_210 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_211 = value_210.get()
                                                                                                                    _stmt_stack[-1].append(value_211)
                                                                                                                    value_212 = (value_211._fields[1].get() if value_211._addressed & (1 << 1) else value_211._fields[1])
                                                                                                                    value_213 = local_t2p_l6888_b91ea132c7_187
                                                                                                                    value_214 = value_212 + value_213
                                                                                                                    value_215 = value_214
                                                                                                                    if math.isnan(value_215):
                                                                                                                        value_215 = 0
                                                                                                                    elif math.isinf(value_215):
                                                                                                                        value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_215 = int(value_215)
                                                                                                                    value_216 = int(value_215) & ((1 << 64) - 1)
                                                                                                                    if value_216 < 0 or value_216 >= len(value_209.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_217 = value_209.cells[value_216].get()
                                                                                                                    value_218 = _Cell(value_217)
                                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                                    value_219 = fn_t2p_rt_json_ts_hexValue_5155____50d91715c8(state, value_218)
                                                                                                                    value_205 = value_219
                                                                                                                else:
                                                                                                                    value_220 = -(1.0)
                                                                                                                    value_205 = value_220
                                                                                                                local_t2p_l6889_9ec9d5742e_220 = value_205
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_222 = local_t2p_l6889_9ec9d5742e_220
                                                                                                                value_223 = value_222 < 0.0
                                                                                                                if value_223:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_224 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                        _stmt_stack[-1].append(value_224)
                                                                                                                        value_225 = _Cell(value_224)
                                                                                                                        _stmt_stack[-1].append(value_225)
                                                                                                                        value_226 = _Cell("Bad Unicode escape")
                                                                                                                        _stmt_stack[-1].append(value_226)
                                                                                                                        value_227 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                                        _stmt_stack[-1].append(value_227)
                                                                                                                        if value_227 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_228 = value_227.get()
                                                                                                                        _stmt_stack[-1].append(value_228)
                                                                                                                        value_229 = (value_228._fields[1].get() if value_228._addressed & (1 << 1) else value_228._fields[1])
                                                                                                                        value_230 = local_t2p_l6888_b91ea132c7_187
                                                                                                                        value_231 = value_229 + value_230
                                                                                                                        value_232 = _Cell(value_231)
                                                                                                                        _stmt_stack[-1].append(value_232)
                                                                                                                        value_233 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_225, value_226, value_232)
                                                                                                                        _stmt_stack[-1].append(value_233)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        raise _Return("")
                                                                                                                else:
                                                                                                                    pass
                                                                                                            try:
                                                                                                                value_234 = local_t2p_l6887_730c0214f9_186
                                                                                                                value_235 = value_234 * 16.0
                                                                                                                value_236 = local_t2p_l6889_9ec9d5742e_220
                                                                                                                value_237 = value_235 + value_236
                                                                                                                local_t2p_l6887_730c0214f9_186 = value_237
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
                                                                                                                value_238 = local_t2p_l6888_b91ea132c7_187
                                                                                                                value_239 = value_238 + 1.0
                                                                                                                local_t2p_l6888_b91ea132c7_187 = value_239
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
                                                                                                value_240 = local_t2p_l6884_2287cc802a_14.get()
                                                                                                _stmt_stack[-1].append(value_240)
                                                                                                if value_240 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_241 = value_240.get()
                                                                                                _stmt_stack[-1].append(value_241)
                                                                                                value_242 = local_t2p_l6887_730c0214f9_186
                                                                                                value_243 = value_241.capacity
                                                                                                try:
                                                                                                    value_241.cells.append(_Cell(value_242))
                                                                                                    value_244 = len(value_241.cells)
                                                                                                    value_241.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
                                                                                                    if value_241.capacity != value_243:
                                                                                                        value_241.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                            try:
                                                                                                value_245 = None
                                                                                                try:
                                                                                                    value_247 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                    if value_247 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_248 = value_247.get()
                                                                                                    value_246 = value_248
                                                                                                except PortableFault as value_249:
                                                                                                    value_245 = value_249
                                                                                                    value_246 = None
                                                                                                value_250 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                if value_250 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_251 = value_250.get()
                                                                                                value_252 = (value_251._fields[1].get() if value_251._addressed & (1 << 1) else value_251._fields[1])
                                                                                                value_253 = value_252 + 4.0
                                                                                                if value_245 is not None:
                                                                                                    raise value_245
                                                                                                value_246._cell(1).value = value_253
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_186()
                                                                                    else:
                                                                                        def value_254():
                                                                                            nonlocal local_t2p_l6885_24c2d71962_45, local_t2p_l6886_24d78009fb_137
                                                                                            with _roots.heap.statement_context:
                                                                                                value_255 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                _stmt_stack[-1].append(value_255)
                                                                                                value_256 = _Cell(value_255)
                                                                                                _stmt_stack[-1].append(value_256)
                                                                                                value_257 = _Cell("Bad escaped character")
                                                                                                _stmt_stack[-1].append(value_257)
                                                                                                value_258 = local_t2p_l6882_e892afafe4_0.get()
                                                                                                _stmt_stack[-1].append(value_258)
                                                                                                if value_258 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_259 = value_258.get()
                                                                                                _stmt_stack[-1].append(value_259)
                                                                                                value_260 = (value_259._fields[1].get() if value_259._addressed & (1 << 1) else value_259._fields[1])
                                                                                                value_261 = _Cell(value_260)
                                                                                                _stmt_stack[-1].append(value_261)
                                                                                                value_262 = fn_t2p_rt_json_ts_failPos_2057____19165e4728(state, value_256, value_257, value_261)
                                                                                                _stmt_stack[-1].append(value_262)
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Return("")
                                                                                        value_254()
                                            value_159()
                            try:
                                value_263 = None
                                try:
                                    value_265 = local_t2p_l6882_e892afafe4_0.get()
                                    if value_265 is None:
                                        raise PortableFault(1, None)
                                    value_266 = value_265.get()
                                    value_264 = value_266
                                except PortableFault as value_267:
                                    value_263 = value_267
                                    value_264 = None
                                value_268 = local_t2p_l6882_e892afafe4_0.get()
                                if value_268 is None:
                                    raise PortableFault(1, None)
                                value_269 = value_268.get()
                                value_270 = (value_269._fields[1].get() if value_269._addressed & (1 << 1) else value_269._fields[1])
                                value_271 = value_270 + 1.0
                                if value_263 is not None:
                                    raise value_263
                                value_264._cell(1).value = value_271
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

_linked_fn_t2p_rt_json_ts_parseValue_6801____554fe027d5 = False
def fn_t2p_rt_json_ts_parseValue_6801____554fe027d5(state, local_t2p_l6890_5a083e9aba_0):
    "Generated function: fn_t2p_rt_json_ts_parseValue_6801____554fe027d5"
    global _linked_fn_t2p_rt_json_ts_parseValue_6801____554fe027d5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseValue_6801____554fe027d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseValue_6801____554fe027d5 = True
    with state._heap.frame(state, (local_t2p_l6890_5a083e9aba_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6890_5a083e9aba_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6890_5a083e9aba_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = local_t2p_l6890_5a083e9aba_0.get()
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
                value_15 = value_7 >= value_14
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Unexpected end of JSON input")
                        _stmt_stack[-1].append(value_16)
                        value_17 = fn_t2p_rt_json_ts_fail_1862____51296ed0f8(state, value_16)
                        _stmt_stack[-1].append(value_17)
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
                value_18 = local_t2p_l6890_5a083e9aba_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = local_t2p_l6890_5a083e9aba_0.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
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
                local_t2p_l6891_45b0384eab_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l6891_45b0384eab_27
                value_30 = value_29 == 34.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_json_ts_parseString_5412____561a577b72(state, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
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
                value_36 = local_t2p_l6891_45b0384eab_27
                value_37 = value_36 == 45.0
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l6891_45b0384eab_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = fn_t2p_rt_json_ts_isDigit_3938____31ec25ccd5(state, value_40)
                    value_38 = value_41
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = fn_t2p_rt_json_ts_parseNumber_4012____774e708d6e(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l6891_45b0384eab_27
                value_46 = value_45 == 123.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = fn_t2p_rt_json_ts_parseObject_7435____255b0fb162(state, value_48)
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
                value_50 = local_t2p_l6891_45b0384eab_27
                value_51 = value_50 == 91.0
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = fn_t2p_rt_json_ts_parseArray_8269____344204955c(state, value_53)
                        _stmt_stack[-1].append(value_54)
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
                value_55 = local_t2p_l6891_45b0384eab_27
                value_56 = value_55 == 116.0
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("true")
                        _stmt_stack[-1].append(value_59)
                        value_60 = True
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = fn_t2p_rt_json_ts_literal_3655____a2ec10924d(state, value_58, value_59, value_62)
                        _stmt_stack[-1].append(value_63)
                        _roots.operands[0].append(value_63)
                        return value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l6891_45b0384eab_27
                value_65 = value_64 == 102.0
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("false")
                        _stmt_stack[-1].append(value_68)
                        value_69 = False
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = fn_t2p_rt_json_ts_literal_3655____a2ec10924d(state, value_67, value_68, value_71)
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
                value_73 = local_t2p_l6891_45b0384eab_27
                value_74 = value_73 == 110.0
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l6890_5a083e9aba_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("null")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = fn_t2p_rt_json_ts_literal_3655____a2ec10924d(state, value_76, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        _roots.operands[0].append(value_80)
                        return value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l6890_5a083e9aba_0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l6890_5a083e9aba_0.get()
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("")
                _stmt_stack[-1].append(value_87)
                value_88 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_82, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_parseObject_7435____255b0fb162 = False
def fn_t2p_rt_json_ts_parseObject_7435____255b0fb162(state, local_t2p_l6892_c1c3b51dd3_0):
    "Generated function: fn_t2p_rt_json_ts_parseObject_7435____255b0fb162"
    global _linked_fn_t2p_rt_json_ts_parseObject_7435____255b0fb162, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_json_ts_parseObject_7435____255b0fb162:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_json_ts_parseObject_7435____255b0fb162 = True
    with state._heap.frame(state, (local_t2p_l6892_c1c3b51dd3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6892_c1c3b51dd3_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l6892_c1c3b51dd3_0.get()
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
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_11)
                local_t2p_l6893_048f582952_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6892_c1c3b51dd3_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6892_c1c3b51dd3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(125.0)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_17, value_18)
                if value_19:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l6892_c1c3b51dd3_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        value_25 = local_t2p_l6892_c1c3b51dd3_0.get()
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = value_27 + 1.0
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(1).value = value_28
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_29 = local_t2p_l6893_048f582952_11.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                local_t2p_l6894_4f0f8886ca_30 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(34.0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_37, value_38)
                                    value_40 = not (value_39)
                                    if value_40:
                                        def value_41():
                                            nonlocal local_t2p_l6894_4f0f8886ca_30
                                            _stmt_stack.append([])
                                            try:
                                                value_42 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                _stmt_stack[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = local_t2p_l6894_4f0f8886ca_30
                                                if value_48:
                                                    value_49 = "Expected property name or '}'"
                                                else:
                                                    value_49 = "Expected double-quoted property name"
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_43, value_47, value_50)
                                                _stmt_stack[-1].append(value_51)
                                                _roots.operands[0].append(value_51)
                                                return (value_51,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_41()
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
                                    local_t2p_l6894_4f0f8886ca_30 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = fn_t2p_rt_json_ts_parseString_5412____561a577b72(state, value_53)
                                    local_t2p_l6895_91b54014d8_54 = value_54
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(58.0)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_60, value_61)
                                    value_63 = not (value_62)
                                    if value_63:
                                        def value_64():
                                            nonlocal local_t2p_l6894_4f0f8886ca_30, local_t2p_l6895_91b54014d8_54
                                            _stmt_stack.append([])
                                            try:
                                                value_65 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                _stmt_stack[-1].append(value_67)
                                                if value_67 is None:
                                                    raise PortableFault(1, None)
                                                value_68 = value_67.get()
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell("Expected ':' after property name")
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_66, value_70, value_71)
                                                _stmt_stack[-1].append(value_72)
                                                _roots.operands[0].append(value_72)
                                                return (value_72,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_64()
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
                                    value_73 = None
                                    try:
                                        value_75 = local_t2p_l6892_c1c3b51dd3_0.get()
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        value_74 = value_76
                                    except PortableFault as value_77:
                                        value_73 = value_77
                                        value_74 = None
                                    value_78 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                                    value_81 = value_80 + 1.0
                                    if value_73 is not None:
                                        raise value_73
                                    value_74._cell(1).value = value_81
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_82 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = fn_t2p_rt_json_ts_parseValue_6801____554fe027d5(state, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l6896_c3e074250c_84 = _roots.bind(_Cell(value_84))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l6893_048f582952_11.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                                    value_88 = value_87 == 6
                                    if value_88:
                                        def value_89():
                                            nonlocal local_t2p_l6894_4f0f8886ca_30, local_t2p_l6895_91b54014d8_54
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = local_t2p_l6893_048f582952_11.get()
                                                _stmt_stack[-1].append(value_90)
                                                if value_90.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_91 = value_90._read(0)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = local_t2p_l6895_91b54014d8_54
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = local_t2p_l6896_c3e074250c_84.get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(True)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(True)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(True)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_92, value_94, value_97, value_98, value_99, value_100)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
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
                                    value_102 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_103)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_105 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(44.0)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_106, value_107)
                                    if value_108:
                                        def value_109():
                                            nonlocal local_t2p_l6894_4f0f8886ca_30, local_t2p_l6895_91b54014d8_54
                                            try:
                                                value_110 = None
                                                try:
                                                    value_112 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                    if value_112 is None:
                                                        raise PortableFault(1, None)
                                                    value_113 = value_112.get()
                                                    value_111 = value_113
                                                except PortableFault as value_114:
                                                    value_110 = value_114
                                                    value_111 = None
                                                value_115 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                                                value_118 = value_117 + 1.0
                                                if value_110 is not None:
                                                    raise value_110
                                                value_111._cell(1).value = value_118
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_109()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_119 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(125.0)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_120, value_121)
                                    if value_122:
                                        def value_123():
                                            nonlocal local_t2p_l6894_4f0f8886ca_30, local_t2p_l6895_91b54014d8_54
                                            try:
                                                value_124 = None
                                                try:
                                                    value_126 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                    if value_126 is None:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_126.get()
                                                    value_125 = value_127
                                                except PortableFault as value_128:
                                                    value_124 = value_128
                                                    value_125 = None
                                                value_129 = local_t2p_l6892_c1c3b51dd3_0.get()
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_130 = value_129.get()
                                                value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                                                value_132 = value_131 + 1.0
                                                if value_124 is not None:
                                                    raise value_124
                                                value_125._cell(1).value = value_132
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_133 = local_t2p_l6893_048f582952_11.get()
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                                _stmt_stack[-1].append(value_134)
                                                _roots.operands[0].append(value_134)
                                                return (value_134,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_123()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l6892_c1c3b51dd3_0.get()
                                    _stmt_stack[-1].append(value_137)
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = (value_138._fields[1].get() if value_138._addressed & (1 << 1) else value_138._fields[1])
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("Expected ',' or '}' after property value")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_136, value_140, value_141)
                                    _stmt_stack[-1].append(value_142)
                                    _roots.operands[0].append(value_142)
                                    return value_142
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_json_ts_parseArray_8269____344204955c = False
def fn_t2p_rt_json_ts_parseArray_8269____344204955c(state, local_t2p_l6897_964c012035_0):
    "Generated function: fn_t2p_rt_json_ts_parseArray_8269____344204955c"
    global _linked_fn_t2p_rt_json_ts_parseArray_8269____344204955c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_json_ts_parseArray_8269____344204955c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_json_ts_parseArray_8269____344204955c = True
    with state._heap.frame(state, (local_t2p_l6897_964c012035_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6897_964c012035_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l6897_964c012035_0.get()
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
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l6898_002b5ede22_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6898_002b5ede22_11)
                    value_14 = value_13
                local_t2p_l6899_08711dff7e_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6899_08711dff7e_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6897_964c012035_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6897_964c012035_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(93.0)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_20, value_21)
                if value_22:
                    try:
                        value_23 = None
                        try:
                            value_25 = local_t2p_l6897_964c012035_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_24 = value_26
                        except PortableFault as value_27:
                            value_23 = value_27
                            value_24 = None
                        value_28 = local_t2p_l6897_964c012035_0.get()
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                        value_31 = value_30 + 1.0
                        if value_23 is not None:
                            raise value_23
                        value_24._cell(1).value = value_31
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l6899_08711dff7e_14
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l6899_08711dff7e_14
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_json_ts_parseValue_6801____554fe027d5(state, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = value_37.capacity
                                try:
                                    value_37.cells.append(_Cell(value_40))
                                    value_42 = len(value_37.cells)
                                    value_37.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                    if value_37.capacity != value_41:
                                        value_37.owner = object()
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
                                value_43 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(44.0)
                                _stmt_stack[-1].append(value_48)
                                value_49 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_47, value_48)
                                if value_49:
                                    try:
                                        value_50 = None
                                        try:
                                            value_52 = local_t2p_l6897_964c012035_0.get()
                                            if value_52 is None:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.get()
                                            value_51 = value_53
                                        except PortableFault as value_54:
                                            value_50 = value_54
                                            value_51 = None
                                        value_55 = local_t2p_l6897_964c012035_0.get()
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
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_59 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(93.0)
                                _stmt_stack[-1].append(value_61)
                                value_62 = fn_t2p_rt_json_ts_at_3543____fab65275ef(state, value_60, value_61)
                                if value_62:
                                    try:
                                        value_63 = None
                                        try:
                                            value_65 = local_t2p_l6897_964c012035_0.get()
                                            if value_65 is None:
                                                raise PortableFault(1, None)
                                            value_66 = value_65.get()
                                            value_64 = value_66
                                        except PortableFault as value_67:
                                            value_63 = value_67
                                            value_64 = None
                                        value_68 = local_t2p_l6897_964c012035_0.get()
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                        value_71 = value_70 + 1.0
                                        if value_63 is not None:
                                            raise value_63
                                        value_64._cell(1).value = value_71
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l6899_08711dff7e_14
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_73)
                                        _stmt_stack[-1].append(value_74)
                                        _roots.operands[0].append(value_74)
                                        return value_74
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
                                value_75 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l6897_964c012035_0.get()
                                _stmt_stack[-1].append(value_77)
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell("Expected ',' or ']' after array element")
                                _stmt_stack[-1].append(value_81)
                                value_82 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_76, value_80, value_81)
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

_linked_fn_t2p_rt_json_ts_internalize_8797____0b379e02f8 = False
def fn_t2p_rt_json_ts_internalize_8797____0b379e02f8(state, local_t2p_l6900_9194a25e76_0, local_t2p_l6901_278405ffde_1, local_t2p_l6902_fc1e4aef99_2):
    "Generated function: fn_t2p_rt_json_ts_internalize_8797____0b379e02f8"
    global _linked_fn_t2p_rt_json_ts_internalize_8797____0b379e02f8, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_internalize_8797____0b379e02f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_internalize_8797____0b379e02f8 = True
    with state._heap.frame(state, (local_t2p_l6900_9194a25e76_0, local_t2p_l6901_278405ffde_1, local_t2p_l6902_fc1e4aef99_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6900_9194a25e76_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6901_278405ffde_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6903_a0eb429ec4_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l6903_a0eb429ec4_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 6
                if value_13:
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l6903_a0eb429ec4_9.get()
                            if value_14.tag != 6:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                            value_18 = _storage._copy_798546d244897c(value_17, False)
                            local_t2p_l6904_9253c1ead3_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l6904_9253c1ead3_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l6904_9253c1ead3_18
                            value_22 = _storage._read_tag_798546d244897c(value_20, _stmt_stack[-1])
                            value_23 = value_22 == 3
                            if value_23:
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l6903_a0eb429ec4_9.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_26)
                                    local_t2p_l6905_330868561d_27 = value_27
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l6906_e9f491a4d0_28 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_30 = local_t2p_l6906_e9f491a4d0_28
                                                value_31 = local_t2p_l6905_330868561d_27
                                                value_32 = value_30 < value_31
                                                value_33 = value_32
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_33:
                                                break
                                            try:
                                                def value_34():
                                                    nonlocal local_t2p_l6905_330868561d_27, local_t2p_l6906_e9f491a4d0_28
                                                    with _roots.heap.statement_context:
                                                        value_35 = local_t2p_l6903_a0eb429ec4_9.get()
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_38 = local_t2p_l6906_e9f491a4d0_28
                                                                local_t2p_l6907_4279a7ff70_38 = value_38
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_40 = local_t2p_l6907_4279a7ff70_38
                                                            value_41 = value_40 == 0.0
                                                            if value_41:
                                                                value_42 = "0"
                                                            else:
                                                                value_43 = local_t2p_l6907_4279a7ff70_38
                                                                value_44 = _roots.keep(_t2p_float_text(value_43, 64, "Decimal"))
                                                                value_42 = value_44
                                                            value_45 = _roots.keep(value_42)
                                                        value_46 = "" + value_45
                                                        value_47 = value_46 + ""
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = local_t2p_l6902_fc1e4aef99_2.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = fn_t2p_rt_json_ts_revive_9314____1210455af0(state, value_37, value_48, value_51)
                                                value_34()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_53():
                                                    nonlocal local_t2p_l6905_330868561d_27, local_t2p_l6906_e9f491a4d0_28
                                                    try:
                                                        value_54 = local_t2p_l6906_e9f491a4d0_28
                                                        value_55 = value_54 + 1.0
                                                        local_t2p_l6906_e9f491a4d0_28 = value_55
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_53()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_56 = local_t2p_l6903_a0eb429ec4_9.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_73e301235121.fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        local_t2p_l6908_2d2cec6172_59 = _roots.bind(_Cell(value_59))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_61():
                                            try:
                                                local_t2p_l6909_2826a54cad_61 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_63 = local_t2p_l6909_2826a54cad_61
                                                        value_64 = local_t2p_l6908_2d2cec6172_59.get()
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        value_66 = len(value_65.cells)
                                                        value_67 = int(value_66) & ((1 << 64) - 1)
                                                        value_68 = float(value_67)
                                                        value_69 = value_63 < value_68
                                                        value_70 = value_69
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_70:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l6903_a0eb429ec4_9.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = _Cell(value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l6908_2d2cec6172_59.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = local_t2p_l6909_2826a54cad_61
                                                            value_77 = value_76
                                                            if math.isnan(value_77):
                                                                value_77 = 0
                                                            elif math.isinf(value_77):
                                                                value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                            else:
                                                                value_77 = int(value_77)
                                                            value_78 = int(value_77) & ((1 << 64) - 1)
                                                            if value_78 < 0 or value_78 >= len(value_75.cells):
                                                                raise PortableFault(1, None)
                                                            value_79 = value_75.cells[value_78].get()
                                                            value_80 = _Cell(value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = local_t2p_l6902_fc1e4aef99_2.get()
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = fn_t2p_rt_json_ts_revive_9314____1210455af0(state, value_73, value_80, value_83)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_85 = local_t2p_l6909_2826a54cad_61
                                                            value_86 = value_85 + 1.0
                                                            local_t2p_l6909_2826a54cad_61 = value_86
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_61()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l6902_fc1e4aef99_2.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l6900_9194a25e76_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                with _roots.heap.scope_context:
                    try:
                        value_93 = local_t2p_l6901_278405ffde_1.get()
                        value_94 = value_93
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_94,))
                        value_96 = _Cell(value_95)
                        value_97 = local_t2p_l6903_a0eb429ec4_9.get()
                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                        value_99 = _Cell(value_98)
                        value_100 = _Vector([value_96, value_99], 2)
                        local_t2p_l6910_c67520a1b4_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l6910_c67520a1b4_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_89, value_92, value_104)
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

_linked_fn_t2p_rt_json_ts_revive_9314____1210455af0 = False
def fn_t2p_rt_json_ts_revive_9314____1210455af0(state, local_t2p_l6911_34a31fb16b_0, local_t2p_l6912_2f12276bd6_1, local_t2p_l6913_c6b5bac291_2) -> None:
    "Generated function: fn_t2p_rt_json_ts_revive_9314____1210455af0"
    global _linked_fn_t2p_rt_json_ts_revive_9314____1210455af0, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_json_ts_revive_9314____1210455af0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_json_ts_revive_9314____1210455af0 = True
    with state._heap.frame(state, (local_t2p_l6911_34a31fb16b_0, local_t2p_l6912_2f12276bd6_1, local_t2p_l6913_c6b5bac291_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6911_34a31fb16b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6912_2f12276bd6_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6913_c6b5bac291_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_json_ts_internalize_8797____0b379e02f8(state, value_6, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l6914_eebb279e0e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l6914_eebb279e0e_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6914_eebb279e0e_12
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l6911_34a31fb16b_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6912_2f12276bd6_1.get()
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e(state, value_19, value_21, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l6911_34a31fb16b_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l6912_2f12276bd6_1.get()
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l6914_eebb279e0e_12
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_26, value_28, value_31)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30 = False
def fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30(state, local_t2p_l6915_ce7424d069_0, local_t2p_l6916_0cbfc424d4_1):
    "Generated function: fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30"
    global _linked_fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30, unit_51fda80c043a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30 = True
    with state._heap.frame(state, (local_t2p_l6915_ce7424d069_0, local_t2p_l6916_0cbfc424d4_1,)) as _roots:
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
                                value_3 = local_t2p_l6915_ce7424d069_0.get()
                                value_4 = value_3.encode('utf-16-le')
                                def value_5(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_6 = value_5(value_4)
                                local_t2p_l6917_35afb9b769_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l6917_35afb9b769_6)
                            value_9 = value_8
                        value_10 = local_t2p_l6915_ce7424d069_0.get()
                        value_11 = _roots.keep(Type_t2p_rt_json_ts_JsonState_992____5f92c373b6(value_9, 0.0, value_10))
                        local_t2p_l6918_6251e6737b_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6918_6251e6737b_11)
                    value_14 = value_13
                local_t2p_l6919_064c98b6c6_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6919_064c98b6c6_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6919_064c98b6c6_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_json_ts_parseValue_6801____554fe027d5(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l6920_35c8da5f1c_18 = value_18
                _roots.scopes[-1].append(local_t2p_l6920_35c8da5f1c_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l6919_064c98b6c6_14
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_json_ts_skipSpace_1291____ccf0921346(state, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l6919_064c98b6c6_14
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = local_t2p_l6919_064c98b6c6_14
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = value_25 < value_32
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l6919_064c98b6c6_14
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l6919_064c98b6c6_14
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("after JSON")
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_json_ts_unexpected_2432____a4cba7032f(state, value_35, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l6916_0cbfc424d4_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_44)
                value_46 = not (value_45)
                if value_46:
                    try:
                        value_47 = local_t2p_l6920_35c8da5f1c_18
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[0].append(value_48)
                        return value_48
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
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_49)
                local_t2p_l6921_ff9dd064a7_49 = value_49
                _roots.scopes[-1].append(local_t2p_l6921_ff9dd064a7_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l6921_ff9dd064a7_49
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6920_35c8da5f1c_18
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_53, value_54, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l6921_ff9dd064a7_49
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l6916_0cbfc424d4_1.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_json_ts_internalize_8797____0b379e02f8(state, value_61, value_62, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc = False
def fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc(state, local_t2p_l6922_eb9843ff16_0, local_t2p_l6923_7b93615e67_1):
    "Generated function: fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc"
    global _linked_fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc = True
    with state._heap.frame(state, (local_t2p_l6922_eb9843ff16_0, local_t2p_l6923_7b93615e67_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6923_7b93615e67_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l6923_7b93615e67_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = 0.0
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_16)
                    value_9 = value_17
                else:
                    value_9 = "undefined"
                local_t2p_l6924_6c98e25b59_17 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6924_6c98e25b59_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6923_7b93615e67_1.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 > 1.0
                if value_26:
                    value_28 = local_t2p_l6923_7b93615e67_1.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = 1.0
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_29.cells):
                        raise PortableFault(1, None)
                    value_32 = value_29.cells[value_31].get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_27 = value_33
                else:
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_34)
                    value_27 = value_34
                value_35 = _Cell(value_27)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_json_ts_jsJsonParse_9555____ee604f6d30(state, value_20, value_35)
                _stmt_stack[-1].append(value_36)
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

def fn_t2p_rt_json_ts_write_10377____b974e1607c(state, local_t2p_l6925_b9520478e4_0, local_t2p_l6926_0bcec5f1d3_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_write_10377____b974e1607c"
    with state._heap.frame(state, (local_t2p_l6925_b9520478e4_0, local_t2p_l6926_0bcec5f1d3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l6926_0bcec5f1d3_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l6927_d55b06c766_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l6927_d55b06c766_6)
                    value_9 = value_8
                local_t2p_l6928_002e5f64a5_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6928_002e5f64a5_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6929_916985469d_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l6929_916985469d_10
                            value_13 = local_t2p_l6928_002e5f64a5_9
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l6925_b9520478e4_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l6928_002e5f64a5_9
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l6929_916985469d_10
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
                                value_30 = value_23.capacity
                                try:
                                    value_23.cells.append(_Cell(value_29))
                                    value_31 = len(value_23.cells)
                                    value_23.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                                    if value_23.capacity != value_30:
                                        value_23.owner = object()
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
                                value_32 = local_t2p_l6929_916985469d_10
                                value_33 = value_32 + 1.0
                                local_t2p_l6929_916985469d_10 = value_33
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

def fn_t2p_rt_json_ts_quote_10556____a5bf1caa82(state, local_t2p_l6930_94eb40f00e_0, local_t2p_l6931_0e41ee909d_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_quote_10556____a5bf1caa82"
    with state._heap.frame(state, (local_t2p_l6930_94eb40f00e_0, local_t2p_l6931_0e41ee909d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l6931_0e41ee909d_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l6932_f92e1c0101_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l6932_f92e1c0101_6)
                    value_9 = value_8
                local_t2p_l6933_342398d4c0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6933_342398d4c0_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = state.global_t2p_rt_json_ts_hexDigits_10515____a0b7ed68c9.get()
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l6934_8b77bc8877_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l6934_8b77bc8877_14)
                    value_17 = value_16
                local_t2p_l6935_88d952c5c5_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6930_94eb40f00e_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(34.0))
                    value_24 = len(value_22.cells)
                    value_22.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                    if value_22.capacity != value_23:
                        value_22.owner = object()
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
                try:
                    local_t2p_l6936_46ca3a9036_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l6936_46ca3a9036_24
                            value_27 = local_t2p_l6933_342398d4c0_9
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
                            try:
                                value_34 = local_t2p_l6933_342398d4c0_9
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                value_36 = local_t2p_l6936_46ca3a9036_24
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
                                local_t2p_l6937_b4be1474aa_39 = value_39
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_41 = local_t2p_l6937_b4be1474aa_39
                                value_42 = value_41 == 34.0
                                value_43 = value_42
                                if not value_42:
                                    value_44 = local_t2p_l6937_b4be1474aa_39
                                    value_45 = value_44 == 92.0
                                    value_43 = value_45
                                if value_43:
                                    _stmt_stack.append([])
                                    try:
                                        value_46 = local_t2p_l6930_94eb40f00e_0.get()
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
                                        value_50 = value_49.capacity
                                        try:
                                            value_49.cells.append(_Cell(92.0))
                                            value_51 = len(value_49.cells)
                                            value_49.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                            if value_49.capacity != value_50:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = local_t2p_l6930_94eb40f00e_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l6937_b4be1474aa_39
                                        value_57 = value_55.capacity
                                        try:
                                            value_55.cells.append(_Cell(value_56))
                                            value_58 = len(value_55.cells)
                                            value_55.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                            if value_55.capacity != value_57:
                                                value_55.owner = object()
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
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l6937_b4be1474aa_39
                                        value_60 = value_59 == 8.0
                                        if value_60:
                                            def value_61():
                                                nonlocal local_t2p_l6936_46ca3a9036_24, local_t2p_l6937_b4be1474aa_39
                                                _stmt_stack.append([])
                                                try:
                                                    value_62 = local_t2p_l6930_94eb40f00e_0.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell("\\b")
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_63, value_64)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                            def value_66():
                                                nonlocal local_t2p_l6936_46ca3a9036_24, local_t2p_l6937_b4be1474aa_39
                                                with _roots.heap.statement_context:
                                                    value_67 = local_t2p_l6937_b4be1474aa_39
                                                    value_68 = value_67 == 9.0
                                                    if value_68:
                                                        with _roots.heap.statement_context:
                                                            value_69 = local_t2p_l6930_94eb40f00e_0.get()
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = _Cell(value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell("\\t")
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_70, value_71)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l6937_b4be1474aa_39
                                                            value_74 = value_73 == 10.0
                                                            if value_74:
                                                                with _roots.heap.statement_context:
                                                                    value_75 = local_t2p_l6930_94eb40f00e_0.get()
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = _Cell(value_75)
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = _Cell("\\n")
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_76, value_77)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_79 = local_t2p_l6937_b4be1474aa_39
                                                                    value_80 = value_79 == 12.0
                                                                    if value_80:
                                                                        with _roots.heap.statement_context:
                                                                            value_81 = local_t2p_l6930_94eb40f00e_0.get()
                                                                            _stmt_stack[-1].append(value_81)
                                                                            value_82 = _Cell(value_81)
                                                                            _stmt_stack[-1].append(value_82)
                                                                            value_83 = _Cell("\\f")
                                                                            _stmt_stack[-1].append(value_83)
                                                                            value_84 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_82, value_83)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_85 = local_t2p_l6937_b4be1474aa_39
                                                                            value_86 = value_85 == 13.0
                                                                            if value_86:
                                                                                with _roots.heap.statement_context:
                                                                                    value_87 = local_t2p_l6930_94eb40f00e_0.get()
                                                                                    _stmt_stack[-1].append(value_87)
                                                                                    value_88 = _Cell(value_87)
                                                                                    _stmt_stack[-1].append(value_88)
                                                                                    value_89 = _Cell("\\r")
                                                                                    _stmt_stack[-1].append(value_89)
                                                                                    value_90 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_88, value_89)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_91 = local_t2p_l6937_b4be1474aa_39
                                                                                    value_92 = value_91 < 32.0
                                                                                    if value_92:
                                                                                        def value_93():
                                                                                            nonlocal local_t2p_l6936_46ca3a9036_24, local_t2p_l6937_b4be1474aa_39
                                                                                            with _roots.heap.statement_context:
                                                                                                value_94 = local_t2p_l6930_94eb40f00e_0.get()
                                                                                                _stmt_stack[-1].append(value_94)
                                                                                                value_95 = _Cell(value_94)
                                                                                                _stmt_stack[-1].append(value_95)
                                                                                                value_96 = _Cell("\\u00")
                                                                                                _stmt_stack[-1].append(value_96)
                                                                                                value_97 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_95, value_96)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_98 = local_t2p_l6930_94eb40f00e_0.get()
                                                                                                _stmt_stack[-1].append(value_98)
                                                                                                if value_98 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_99 = value_98.get()
                                                                                                _stmt_stack[-1].append(value_99)
                                                                                                value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                                                                                _stmt_stack[-1].append(value_100)
                                                                                                if value_100 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_101 = value_100.get()
                                                                                                _stmt_stack[-1].append(value_101)
                                                                                                value_102 = local_t2p_l6935_88d952c5c5_17.get()
                                                                                                _stmt_stack[-1].append(value_102)
                                                                                                if value_102 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_103 = value_102.get()
                                                                                                _stmt_stack[-1].append(value_103)
                                                                                                value_104 = local_t2p_l6937_b4be1474aa_39
                                                                                                value_105 = local_t2p_l6937_b4be1474aa_39
                                                                                                if 16.0 == 0.0:
                                                                                                    value_106 = float('nan')
                                                                                                else:
                                                                                                    try:
                                                                                                        value_106 = math.fmod(value_105, 16.0)
                                                                                                    except ValueError:
                                                                                                        value_106 = float('nan')
                                                                                                value_107 = value_104 - value_106
                                                                                                if 16.0 == 0.0:
                                                                                                    value_108 = float('nan') if value_107 == 0.0 or math.isnan(value_107) else math.copysign(float('inf'), value_107 * math.copysign(1.0, 16.0))
                                                                                                else:
                                                                                                    value_108 = value_107 / 16.0
                                                                                                value_109 = value_108
                                                                                                if math.isnan(value_109):
                                                                                                    value_109 = 0
                                                                                                elif math.isinf(value_109):
                                                                                                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                                                                else:
                                                                                                    value_109 = int(value_109)
                                                                                                value_110 = int(value_109) & ((1 << 64) - 1)
                                                                                                if value_110 < 0 or value_110 >= len(value_103.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_111 = value_103.cells[value_110].get()
                                                                                                value_112 = value_101.capacity
                                                                                                try:
                                                                                                    value_101.cells.append(_Cell(value_111))
                                                                                                    value_113 = len(value_101.cells)
                                                                                                    value_101.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                                                                                                    if value_101.capacity != value_112:
                                                                                                        value_101.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_114 = local_t2p_l6930_94eb40f00e_0.get()
                                                                                                _stmt_stack[-1].append(value_114)
                                                                                                if value_114 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_115 = value_114.get()
                                                                                                _stmt_stack[-1].append(value_115)
                                                                                                value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                                                                                                _stmt_stack[-1].append(value_116)
                                                                                                if value_116 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_117 = value_116.get()
                                                                                                _stmt_stack[-1].append(value_117)
                                                                                                value_118 = local_t2p_l6935_88d952c5c5_17.get()
                                                                                                _stmt_stack[-1].append(value_118)
                                                                                                if value_118 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_119 = value_118.get()
                                                                                                _stmt_stack[-1].append(value_119)
                                                                                                value_120 = local_t2p_l6937_b4be1474aa_39
                                                                                                if 16.0 == 0.0:
                                                                                                    value_121 = float('nan')
                                                                                                else:
                                                                                                    try:
                                                                                                        value_121 = math.fmod(value_120, 16.0)
                                                                                                    except ValueError:
                                                                                                        value_121 = float('nan')
                                                                                                value_122 = value_121
                                                                                                if math.isnan(value_122):
                                                                                                    value_122 = 0
                                                                                                elif math.isinf(value_122):
                                                                                                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                                                                                else:
                                                                                                    value_122 = int(value_122)
                                                                                                value_123 = int(value_122) & ((1 << 64) - 1)
                                                                                                if value_123 < 0 or value_123 >= len(value_119.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_124 = value_119.cells[value_123].get()
                                                                                                value_125 = value_117.capacity
                                                                                                try:
                                                                                                    value_117.cells.append(_Cell(value_124))
                                                                                                    value_126 = len(value_117.cells)
                                                                                                    value_117.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                                                                                                    if value_117.capacity != value_125:
                                                                                                        value_117.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                        value_93()
                                                                                    else:
                                                                                        def value_127():
                                                                                            nonlocal local_t2p_l6936_46ca3a9036_24, local_t2p_l6937_b4be1474aa_39
                                                                                            with _roots.heap.statement_context:
                                                                                                value_128 = local_t2p_l6930_94eb40f00e_0.get()
                                                                                                _stmt_stack[-1].append(value_128)
                                                                                                if value_128 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_129 = value_128.get()
                                                                                                _stmt_stack[-1].append(value_129)
                                                                                                value_130 = (value_129._fields[0].get() if value_129._addressed & (1 << 0) else value_129._fields[0])
                                                                                                _stmt_stack[-1].append(value_130)
                                                                                                if value_130 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_131 = value_130.get()
                                                                                                _stmt_stack[-1].append(value_131)
                                                                                                value_132 = local_t2p_l6937_b4be1474aa_39
                                                                                                value_133 = value_131.capacity
                                                                                                try:
                                                                                                    value_131.cells.append(_Cell(value_132))
                                                                                                    value_134 = len(value_131.cells)
                                                                                                    value_131.capacity = value_133 if value_134 <= value_133 else max(value_134, max(1, value_133 * 2))
                                                                                                    if value_131.capacity != value_133:
                                                                                                        value_131.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                        value_127()
                                            value_66()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_135 = local_t2p_l6936_46ca3a9036_24
                                value_136 = value_135 + 1.0
                                local_t2p_l6936_46ca3a9036_24 = value_136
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
                value_137 = local_t2p_l6930_94eb40f00e_0.get()
                _stmt_stack[-1].append(value_137)
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                _stmt_stack[-1].append(value_138)
                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                _stmt_stack[-1].append(value_139)
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139.get()
                _stmt_stack[-1].append(value_140)
                value_141 = value_140.capacity
                try:
                    value_140.cells.append(_Cell(34.0))
                    value_142 = len(value_140.cells)
                    value_140.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                    if value_140.capacity != value_141:
                        value_140.owner = object()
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

_linked_fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75 = False
def fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75(state, local_t2p_l6938_3da2d68dc3_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75"
    global _linked_fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75 = True
    with state._heap.frame(state, (local_t2p_l6938_3da2d68dc3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6938_3da2d68dc3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("constructor")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l6939_926f7b1324_6 = value_6
                _roots.scopes[-1].append(local_t2p_l6939_926f7b1324_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6939_926f7b1324_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l6939_926f7b1324_6
                            if value_11.tag != 6:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                            value_15 = _storage._copy_798546d244897c(value_14, False)
                            local_t2p_l6940_73a2f333eb_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l6940_73a2f333eb_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l6940_73a2f333eb_15
                            value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                            value_20 = value_19 == 4
                            if value_20:
                                try:
                                    value_21 = local_t2p_l6940_73a2f333eb_15
                                    if value_21.tag != 4:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.cells[0].get()
                                    return value_22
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
                            value_23 = local_t2p_l6940_73a2f333eb_15
                            value_25 = _storage._read_tag_798546d244897c(value_23, _stmt_stack[-1])
                            value_26 = value_25 == 5
                            if value_26:
                                try:
                                    value_27 = local_t2p_l6940_73a2f333eb_15
                                    if value_27.tag != 5:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.cells[0].get()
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
                            value_29 = local_t2p_l6940_73a2f333eb_15
                            value_31 = _storage._read_tag_798546d244897c(value_29, _stmt_stack[-1])
                            value_32 = value_31 == 10
                            if value_32:
                                try:
                                    value_33 = local_t2p_l6940_73a2f333eb_15
                                    if value_33.tag != 10:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.cells[0].get()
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
                            value_35 = local_t2p_l6940_73a2f333eb_15
                            value_37 = _storage._read_tag_798546d244897c(value_35, _stmt_stack[-1])
                            value_38 = value_37 == 11
                            if value_38:
                                try:
                                    value_39 = local_t2p_l6940_73a2f333eb_15
                                    if value_39.tag != 11:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.cells[0].get()
                                    return value_40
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
            try:
                return "Object"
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

_linked_fn_t2p_rt_json_ts_circular_11784____0ef3f5917e = False
def fn_t2p_rt_json_ts_circular_11784____0ef3f5917e(state, local_t2p_l6941_0bd144af07_0, local_t2p_l6942_a77d90166b_1, local_t2p_l6943_cc4eaef3e8_2):
    "Generated function: fn_t2p_rt_json_ts_circular_11784____0ef3f5917e"
    global _linked_fn_t2p_rt_json_ts_circular_11784____0ef3f5917e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_json_ts_circular_11784____0ef3f5917e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_json_ts_circular_11784____0ef3f5917e = True
    with state._heap.frame(state, (local_t2p_l6941_0bd144af07_0, local_t2p_l6942_a77d90166b_1, local_t2p_l6943_cc4eaef3e8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6944_02a6daef81_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6945_c5bc2759b8_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l6945_c5bc2759b8_4
                            value_7 = local_t2p_l6941_0bd144af07_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_6 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l6941_0bd144af07_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l6945_c5bc2759b8_4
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
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l6942_a77d90166b_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._equal_37f69ecb266d05(value_24, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l6945_c5bc2759b8_4
                                        local_t2p_l6944_02a6daef81_3 = value_28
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
                                value_29 = local_t2p_l6945_c5bc2759b8_4
                                value_30 = value_29 + 1.0
                                local_t2p_l6945_c5bc2759b8_4 = value_30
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
                value_31 = local_t2p_l6941_0bd144af07_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6944_02a6daef81_3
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
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75(state, value_40)
                value_42 = "Converting circular structure to JSON\n    --> starting at object with constructor '" + value_41
                value_43 = value_42 + "'"
                local_t2p_l6946_6f4cff8fc8_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_45 = local_t2p_l6944_02a6daef81_3
                    value_46 = value_45 + 1.0
                    local_t2p_l6947_fc52ab0661_46 = value_46
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_48 = local_t2p_l6947_fc52ab0661_46
                            value_49 = local_t2p_l6941_0bd144af07_0.get()
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_53 = len(value_52.cells)
                            value_54 = int(value_53) & ((1 << 64) - 1)
                            value_55 = float(value_54)
                            value_56 = value_48 < value_55
                            value_57 = value_56
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_57:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l6946_6f4cff8fc8_43
                                value_59 = local_t2p_l6941_0bd144af07_0.get()
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                                _stmt_stack[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l6947_fc52ab0661_46
                                value_64 = value_63
                                if math.isnan(value_64):
                                    value_64 = 0
                                elif math.isinf(value_64):
                                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                else:
                                    value_64 = int(value_64)
                                value_65 = int(value_64) & ((1 << 64) - 1)
                                if value_65 < 0 or value_65 >= len(value_62.cells):
                                    raise PortableFault(1, None)
                                value_66 = value_62.cells[value_65].get()
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = fn_t2p_rt_json_ts_describeKey_12370____c3136a4195(state, value_67)
                                value_69 = "\n    |     " + value_68
                                value_70 = value_69 + " -> object with constructor '"
                                value_71 = local_t2p_l6941_0bd144af07_0.get()
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[6].get() if value_72._addressed & (1 << 6) else value_72._fields[6])
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l6947_fc52ab0661_46
                                value_76 = value_75
                                if math.isnan(value_76):
                                    value_76 = 0
                                elif math.isinf(value_76):
                                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                else:
                                    value_76 = int(value_76)
                                value_77 = int(value_76) & ((1 << 64) - 1)
                                if value_77 < 0 or value_77 >= len(value_74.cells):
                                    raise PortableFault(1, None)
                                value_78 = value_74.cells[value_77].get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = fn_t2p_rt_json_ts_constructorName_11283____eb1b71db75(state, value_80)
                                value_82 = value_70 + value_81
                                value_83 = value_82 + "'"
                                value_84 = value_58 + value_83
                                local_t2p_l6946_6f4cff8fc8_43 = value_84
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_85 = local_t2p_l6947_fc52ab0661_46
                                value_86 = value_85 + 1.0
                                local_t2p_l6947_fc52ab0661_46 = value_86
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
                value_87 = local_t2p_l6946_6f4cff8fc8_43
                value_88 = local_t2p_l6943_cc4eaef3e8_2.get()
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = fn_t2p_rt_json_ts_describeKey_12370____c3136a4195(state, value_89)
                value_91 = "\n    --- " + value_90
                value_92 = value_91 + " closes the circle"
                value_93 = value_87 + value_92
                local_t2p_l6946_6f4cff8fc8_43 = value_93
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l6946_6f4cff8fc8_43
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_json_ts_describeKey_12370____c3136a4195(state, local_t2p_l6948_26cf595b48_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_describeKey_12370____c3136a4195"
    with state._heap.frame(state, (local_t2p_l6948_26cf595b48_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6948_26cf595b48_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6949_baf8406556_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6949_baf8406556_5)
                    value_8 = value_7
                local_t2p_l6950_6686cd2221_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6950_6686cd2221_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l6950_6686cd2221_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                local_t2p_l6951_8c9e690a74_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6952_cfbc250225_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l6952_cfbc250225_16
                            value_19 = local_t2p_l6950_6686cd2221_8
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l6950_6686cd2221_8
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l6952_cfbc250225_16
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                value_32 = value_31 < 48.0
                                value_33 = value_32
                                if not value_32:
                                    value_34 = local_t2p_l6950_6686cd2221_8
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l6952_cfbc250225_16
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
                                    value_40 = value_39 > 57.0
                                    value_33 = value_40
                                if value_33:
                                    try:
                                        local_t2p_l6951_8c9e690a74_15 = False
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
                                value_41 = local_t2p_l6952_cfbc250225_16
                                value_42 = value_41 + 1.0
                                local_t2p_l6952_cfbc250225_16 = value_42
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
                value_43 = local_t2p_l6951_8c9e690a74_15
                if value_43:
                    value_45 = local_t2p_l6948_26cf595b48_0.get()
                    value_46 = "index " + value_45
                    value_47 = value_46 + ""
                    value_44 = value_47
                else:
                    value_48 = local_t2p_l6948_26cf595b48_0.get()
                    value_49 = "property '" + value_48
                    value_50 = value_49 + "'"
                    value_44 = value_50
                return value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_serialize_12737____e258d6d710 = False
def fn_t2p_rt_json_ts_serialize_12737____e258d6d710(state, local_t2p_l6953_35481ac164_0, local_t2p_l6954_988215dbdc_1, local_t2p_l6955_33fee13fb0_2, local_t2p_l6956_ea06cc128a_3) -> bool:
    "Generated function: fn_t2p_rt_json_ts_serialize_12737____e258d6d710"
    global _linked_fn_t2p_rt_json_ts_serialize_12737____e258d6d710, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_serialize_12737____e258d6d710:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_serialize_12737____e258d6d710 = True
    with state._heap.frame(state, (local_t2p_l6953_35481ac164_0, local_t2p_l6954_988215dbdc_1, local_t2p_l6955_33fee13fb0_2, local_t2p_l6956_ea06cc128a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l6956_ea06cc128a_3.get()
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                local_t2p_l6957_aa469a174d_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6957_aa469a174d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l6957_aa469a174d_6.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("toJSON")
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l6958_e5c604ac04_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l6958_e5c604ac04_15)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l6958_e5c604ac04_15
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                            if value_20:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l6958_e5c604ac04_15
                                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = local_t2p_l6957_aa469a174d_6.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_27 = local_t2p_l6955_33fee13fb0_2.get()
                                            value_28 = value_27
                                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_28,))
                                            value_30 = _Cell(value_29)
                                            value_31 = _Vector([value_30], 1)
                                            local_t2p_l6959_5d39d05d06_31 = _roots.bind(_Cell(value_31))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_33 = _roots.keep(local_t2p_l6959_5d39d05d06_31)
                                        value_34 = value_33
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l6957_aa469a174d_6.value = _storage._store_37f69ecb266d05(local_t2p_l6957_aa469a174d_6.value, value_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l6953_35481ac164_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l6953_35481ac164_0.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
                        _stmt_stack[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6954_988215dbdc_1.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = local_t2p_l6955_33fee13fb0_2.get()
                                value_52 = value_51
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_52,))
                                value_54 = _Cell(value_53)
                                value_55 = local_t2p_l6957_aa469a174d_6.get()
                                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_54, value_57], 2)
                                local_t2p_l6960_e541034e45_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l6960_e541034e45_58)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_47, value_50, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l6957_aa469a174d_6.value = _storage._store_37f69ecb266d05(local_t2p_l6957_aa469a174d_6.value, value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l6957_aa469a174d_6.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                value_66 = value_65 == 6
                if value_66:
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l6957_aa469a174d_6.get()
                            if value_67.tag != 6:
                                raise PortableFault(1, None)
                            value_68 = value_67._read(0)
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                            value_71 = _storage._copy_798546d244897c(value_70, False)
                            local_t2p_l6961_98ac622fb6_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l6961_98ac622fb6_71)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l6961_98ac622fb6_71
                            value_75 = _storage._read_tag_798546d244897c(value_73, _stmt_stack[-1])
                            value_76 = value_75 == 21
                            value_77 = value_76
                            if value_76:
                                value_78 = local_t2p_l6961_98ac622fb6_71
                                if value_78.tag != 21:
                                    raise PortableFault(1, None)
                                value_79 = value_78.cells[0].get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = _storage._read_tag_37f69ecb266d05(value_79, _roots.operands[-1])
                                value_81 = value_80 != 5
                                value_77 = value_81
                            if value_77:
                                try:
                                    value_82 = local_t2p_l6961_98ac622fb6_71
                                    if value_82.tag != 21:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.cells[0].get()
                                    value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                    local_t2p_l6957_aa469a174d_6.value = _storage._store_37f69ecb266d05(local_t2p_l6957_aa469a174d_6.value, value_84)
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
            with _roots.heap.statement_context:
                try:
                    value_85 = local_t2p_l6957_aa469a174d_6.get()
                    value_86 = _storage._read_tag_37f69ecb266d05(value_85, None)
                    local_t2p_l6962_fe9d277f57_86 = value_86
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_88 = local_t2p_l6962_fe9d277f57_86
                    value_89 = value_88 == 1
                    if value_89:
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l6953_35481ac164_0.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("null")
                            _stmt_stack[-1].append(value_92)
                            value_93 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_91, value_92)
                        except (_Return, _Thrown) as _stmt_error:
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
                            return True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_94 = local_t2p_l6962_fe9d277f57_86
                            value_95 = value_94 == 2
                            if value_95:
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l6953_35481ac164_0.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l6957_aa469a174d_6.get()
                                    _stmt_stack[-1].append(value_98)
                                    if value_98.tag != 2:
                                        raise PortableFault(1, None)
                                    value_99 = value_98._read(0)
                                    if value_99:
                                        value_100 = "true"
                                    else:
                                        value_100 = "false"
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_97, value_101)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    return True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_103 = local_t2p_l6962_fe9d277f57_86
                                    value_104 = value_103 == 4
                                    if value_104:
                                        def value_105():
                                            nonlocal local_t2p_l6962_fe9d277f57_86
                                            _stmt_stack.append([])
                                            try:
                                                value_106 = local_t2p_l6953_35481ac164_0.get()
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = local_t2p_l6957_aa469a174d_6.get()
                                                _stmt_stack[-1].append(value_108)
                                                if value_108.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_109 = value_108._read(0)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = fn_t2p_rt_json_ts_quote_10556____a5bf1caa82(state, value_107, value_110)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_105()
                                    else:
                                        def value_112():
                                            nonlocal local_t2p_l6962_fe9d277f57_86
                                            with _roots.heap.statement_context:
                                                value_113 = local_t2p_l6962_fe9d277f57_86
                                                value_114 = value_113 == 3
                                                if value_114:
                                                    with _roots.heap.statement_context:
                                                        value_115 = local_t2p_l6957_aa469a174d_6.get()
                                                        _stmt_stack[-1].append(value_115)
                                                        if value_115.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_116 = value_115._read(0)
                                                        value_117 = local_t2p_l6957_aa469a174d_6.get()
                                                        _stmt_stack[-1].append(value_117)
                                                        if value_117.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117._read(0)
                                                        value_119 = value_116 != value_118
                                                        value_120 = value_119
                                                        if not value_119:
                                                            value_121 = local_t2p_l6957_aa469a174d_6.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            if value_121.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121._read(0)
                                                            if 0.0 == 0.0:
                                                                value_123 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                            else:
                                                                value_123 = 1.0 / 0.0
                                                            value_124 = value_122 == value_123
                                                            value_120 = value_124
                                                        value_125 = value_120
                                                        if not value_120:
                                                            value_126 = local_t2p_l6957_aa469a174d_6.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            if value_126.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_127 = value_126._read(0)
                                                            value_128 = -(1.0)
                                                            if 0.0 == 0.0:
                                                                value_129 = float('nan') if value_128 == 0.0 or math.isnan(value_128) else math.copysign(float('inf'), value_128 * math.copysign(1.0, 0.0))
                                                            else:
                                                                value_129 = value_128 / 0.0
                                                            value_130 = value_127 == value_129
                                                            value_125 = value_130
                                                        if value_125:
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l6953_35481ac164_0.get()
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell("null")
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_132, value_133)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_135 = local_t2p_l6953_35481ac164_0.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_137 = local_t2p_l6957_aa469a174d_6.get()
                                                                        if value_137.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_138 = value_137._read(0)
                                                                        local_t2p_l6963_4a59a26d25_138 = value_138
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_140 = local_t2p_l6963_4a59a26d25_138
                                                                    value_141 = value_140 == 0.0
                                                                    if value_141:
                                                                        value_142 = "0"
                                                                    else:
                                                                        value_143 = local_t2p_l6963_4a59a26d25_138
                                                                        value_144 = _roots.keep(_t2p_float_text(value_143, 64, "Decimal"))
                                                                        value_142 = value_144
                                                                    value_145 = _roots.keep(value_142)
                                                                value_146 = "" + value_145
                                                                value_147 = value_146 + ""
                                                                value_148 = _Cell(value_147)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_136, value_148)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(True)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_150 = local_t2p_l6962_fe9d277f57_86
                                                        value_151 = value_150 == 5
                                                        value_152 = value_151
                                                        if not value_151:
                                                            value_153 = local_t2p_l6962_fe9d277f57_86
                                                            value_154 = value_153 == 0
                                                            value_152 = value_154
                                                        if value_152:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_155 = local_t2p_l6962_fe9d277f57_86
                                                                value_156 = value_155 == 6
                                                                if value_156:
                                                                    with _roots.heap.statement_context:
                                                                        value_157 = local_t2p_l6957_aa469a174d_6.get()
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = _Cell(value_158)
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_159)
                                                                        if value_160:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(False)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        try:
                                                                            local_t2p_l6964_da5fd9159a_160 = 0.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_162 = local_t2p_l6964_da5fd9159a_160
                                                                                    value_163 = local_t2p_l6953_35481ac164_0.get()
                                                                                    if value_163 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_164 = value_163.get()
                                                                                    value_165 = (value_164._fields[6].get() if value_164._addressed & (1 << 6) else value_164._fields[6])
                                                                                    if value_165 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_166 = value_165.get()
                                                                                    value_167 = len(value_166.cells)
                                                                                    value_168 = int(value_167) & ((1 << 64) - 1)
                                                                                    value_169 = float(value_168)
                                                                                    value_170 = value_162 < value_169
                                                                                    value_171 = value_170
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_171:
                                                                                    break
                                                                                try:
                                                                                    def value_172():
                                                                                        nonlocal local_t2p_l6962_fe9d277f57_86, local_t2p_l6964_da5fd9159a_160
                                                                                        with _roots.heap.statement_context:
                                                                                            value_173 = local_t2p_l6953_35481ac164_0.get()
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            if value_173 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_174 = value_173.get()
                                                                                            _stmt_stack[-1].append(value_174)
                                                                                            value_175 = (value_174._fields[6].get() if value_174._addressed & (1 << 6) else value_174._fields[6])
                                                                                            _stmt_stack[-1].append(value_175)
                                                                                            if value_175 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_176 = value_175.get()
                                                                                            _stmt_stack[-1].append(value_176)
                                                                                            value_177 = local_t2p_l6964_da5fd9159a_160
                                                                                            value_178 = value_177
                                                                                            if math.isnan(value_178):
                                                                                                value_178 = 0
                                                                                            elif math.isinf(value_178):
                                                                                                value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                                                                            else:
                                                                                                value_178 = int(value_178)
                                                                                            value_179 = int(value_178) & ((1 << 64) - 1)
                                                                                            if value_179 < 0 or value_179 >= len(value_176.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            value_180 = value_176.cells[value_179].get()
                                                                                            _stmt_stack[-1].append(value_180)
                                                                                            value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                                                                                            _stmt_stack[-1].append(value_181)
                                                                                            value_182 = local_t2p_l6957_aa469a174d_6.get()
                                                                                            _stmt_stack[-1].append(value_182)
                                                                                            value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = _storage._equal_37f69ecb266d05(value_181, value_183)
                                                                                            if value_184:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_185 = local_t2p_l6953_35481ac164_0.get()
                                                                                                    _stmt_stack[-1].append(value_185)
                                                                                                    value_186 = _Cell(value_185)
                                                                                                    _stmt_stack[-1].append(value_186)
                                                                                                    value_187 = local_t2p_l6957_aa469a174d_6.get()
                                                                                                    _stmt_stack[-1].append(value_187)
                                                                                                    value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                                                                                                    _stmt_stack[-1].append(value_188)
                                                                                                    value_189 = _Cell(value_188)
                                                                                                    _stmt_stack[-1].append(value_189)
                                                                                                    value_190 = local_t2p_l6955_33fee13fb0_2.get()
                                                                                                    value_191 = _Cell(value_190)
                                                                                                    _stmt_stack[-1].append(value_191)
                                                                                                    value_192 = fn_t2p_rt_json_ts_circular_11784____0ef3f5917e(state, value_186, value_189, value_191)
                                                                                                    _stmt_stack[-1].append(value_192)
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return(False)
                                                                                            else:
                                                                                                pass
                                                                                    value_172()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    def value_193():
                                                                                        nonlocal local_t2p_l6962_fe9d277f57_86, local_t2p_l6964_da5fd9159a_160
                                                                                        try:
                                                                                            value_194 = local_t2p_l6964_da5fd9159a_160
                                                                                            value_195 = value_194 + 1.0
                                                                                            local_t2p_l6964_da5fd9159a_160 = value_195
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    value_193()
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    with _roots.heap.statement_context:
                                                                        value_196 = local_t2p_l6953_35481ac164_0.get()
                                                                        _stmt_stack[-1].append(value_196)
                                                                        if value_196 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_197 = value_196.get()
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = (value_197._fields[6].get() if value_197._addressed & (1 << 6) else value_197._fields[6])
                                                                        _stmt_stack[-1].append(value_198)
                                                                        if value_198 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_199 = value_198.get()
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = local_t2p_l6957_aa469a174d_6.get()
                                                                        _stmt_stack[-1].append(value_200)
                                                                        value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                                                                        _stmt_stack[-1].append(value_201)
                                                                        value_202 = value_199.capacity
                                                                        try:
                                                                            value_199.cells.append(_Cell(value_201))
                                                                            value_203 = len(value_199.cells)
                                                                            value_199.capacity = value_202 if value_203 <= value_202 else max(value_203, max(1, value_202 * 2))
                                                                            if value_199.capacity != value_202:
                                                                                value_199.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                    with _roots.heap.statement_context:
                                                                        value_204 = local_t2p_l6953_35481ac164_0.get()
                                                                        _stmt_stack[-1].append(value_204)
                                                                        if value_204 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_205 = value_204.get()
                                                                        _stmt_stack[-1].append(value_205)
                                                                        value_206 = (value_205._fields[7].get() if value_205._addressed & (1 << 7) else value_205._fields[7])
                                                                        _stmt_stack[-1].append(value_206)
                                                                        if value_206 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_207 = value_206.get()
                                                                        _stmt_stack[-1].append(value_207)
                                                                        value_208 = local_t2p_l6955_33fee13fb0_2.get()
                                                                        value_209 = value_207.capacity
                                                                        try:
                                                                            value_207.cells.append(_Cell(value_208))
                                                                            value_210 = len(value_207.cells)
                                                                            value_207.capacity = value_209 if value_210 <= value_209 else max(value_210, max(1, value_209 * 2))
                                                                            if value_207.capacity != value_209:
                                                                                value_207.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                    with _roots.heap.statement_context:
                                                                        value_211 = local_t2p_l6957_aa469a174d_6.get()
                                                                        _stmt_stack[-1].append(value_211)
                                                                        if value_211.tag != 6:
                                                                            raise PortableFault(1, None)
                                                                        value_212 = value_211._read(0)
                                                                        _stmt_stack[-1].append(value_212)
                                                                        if value_212 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_213 = value_212.get()
                                                                        _stmt_stack[-1].append(value_213)
                                                                        value_214 = (value_213._fields[5].get() if value_213._addressed & (1 << 5) else value_213._fields[5])
                                                                        _stmt_stack[-1].append(value_214)
                                                                        value_216 = _storage._read_tag_798546d244897c(value_214, _stmt_stack[-1])
                                                                        value_217 = value_216 == 3
                                                                        if value_217:
                                                                            with _roots.heap.statement_context:
                                                                                value_218 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_218)
                                                                                value_219 = _Cell(value_218)
                                                                                _stmt_stack[-1].append(value_219)
                                                                                value_220 = local_t2p_l6957_aa469a174d_6.get()
                                                                                _stmt_stack[-1].append(value_220)
                                                                                value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                                                                                _stmt_stack[-1].append(value_221)
                                                                                value_222 = _Cell(value_221)
                                                                                _stmt_stack[-1].append(value_222)
                                                                                value_223 = fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6(state, value_219, value_222)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_224 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_224)
                                                                                value_225 = _Cell(value_224)
                                                                                _stmt_stack[-1].append(value_225)
                                                                                value_226 = local_t2p_l6957_aa469a174d_6.get()
                                                                                _stmt_stack[-1].append(value_226)
                                                                                value_227 = _storage._copy_37f69ecb266d05(value_226, False)
                                                                                _stmt_stack[-1].append(value_227)
                                                                                value_228 = _Cell(value_227)
                                                                                _stmt_stack[-1].append(value_228)
                                                                                value_229 = fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1(state, value_225, value_228)
                                                                    with _roots.heap.statement_context:
                                                                        value_230 = local_t2p_l6953_35481ac164_0.get()
                                                                        _stmt_stack[-1].append(value_230)
                                                                        if value_230 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_231 = value_230.get()
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = (value_231._fields[6].get() if value_231._addressed & (1 << 6) else value_231._fields[6])
                                                                        _stmt_stack[-1].append(value_232)
                                                                        if value_232 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_233 = value_232.get()
                                                                        _stmt_stack[-1].append(value_233)
                                                                        value_234 = len(value_233.cells)
                                                                        value_235 = int(value_234) & ((1 << 64) - 1)
                                                                        value_236 = value_235 > 0
                                                                        if value_236:
                                                                            with _roots.heap.statement_context:
                                                                                value_237 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_237)
                                                                                if value_237 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_238 = value_237.get()
                                                                                _stmt_stack[-1].append(value_238)
                                                                                value_239 = (value_238._fields[6].get() if value_238._addressed & (1 << 6) else value_238._fields[6])
                                                                                _stmt_stack[-1].append(value_239)
                                                                                value_240 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_240)
                                                                                if value_240 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_241 = value_240.get()
                                                                                _stmt_stack[-1].append(value_241)
                                                                                value_242 = (value_241._fields[6].get() if value_241._addressed & (1 << 6) else value_241._fields[6])
                                                                                _stmt_stack[-1].append(value_242)
                                                                                if value_242 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_243 = value_242.get()
                                                                                _stmt_stack[-1].append(value_243)
                                                                                value_244 = len(value_243.cells)
                                                                                value_245 = int(value_244) & ((1 << 64) - 1)
                                                                                value_246 = value_245 - 1
                                                                                value_247 = int(value_246) & ((1 << 64) - 1)
                                                                                if value_239 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_248 = value_239.get()
                                                                                _stmt_stack[-1].append(value_248)
                                                                                if value_247 < 0 or value_247 > len(value_248.cells):
                                                                                    raise PortableFault(1, None)
                                                                                for value_249 in value_248.cells[value_247:]:
                                                                                    value_249.clear()
                                                                                del value_248.cells[value_247:]
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_250 = local_t2p_l6953_35481ac164_0.get()
                                                                        _stmt_stack[-1].append(value_250)
                                                                        if value_250 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_251 = value_250.get()
                                                                        _stmt_stack[-1].append(value_251)
                                                                        value_252 = (value_251._fields[7].get() if value_251._addressed & (1 << 7) else value_251._fields[7])
                                                                        _stmt_stack[-1].append(value_252)
                                                                        if value_252 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_253 = value_252.get()
                                                                        _stmt_stack[-1].append(value_253)
                                                                        value_254 = len(value_253.cells)
                                                                        value_255 = int(value_254) & ((1 << 64) - 1)
                                                                        value_256 = value_255 > 0
                                                                        if value_256:
                                                                            with _roots.heap.statement_context:
                                                                                value_257 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_257)
                                                                                if value_257 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_258 = value_257.get()
                                                                                _stmt_stack[-1].append(value_258)
                                                                                value_259 = (value_258._fields[7].get() if value_258._addressed & (1 << 7) else value_258._fields[7])
                                                                                _stmt_stack[-1].append(value_259)
                                                                                value_260 = local_t2p_l6953_35481ac164_0.get()
                                                                                _stmt_stack[-1].append(value_260)
                                                                                if value_260 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_261 = value_260.get()
                                                                                _stmt_stack[-1].append(value_261)
                                                                                value_262 = (value_261._fields[7].get() if value_261._addressed & (1 << 7) else value_261._fields[7])
                                                                                _stmt_stack[-1].append(value_262)
                                                                                if value_262 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_263 = value_262.get()
                                                                                _stmt_stack[-1].append(value_263)
                                                                                value_264 = len(value_263.cells)
                                                                                value_265 = int(value_264) & ((1 << 64) - 1)
                                                                                value_266 = value_265 - 1
                                                                                value_267 = int(value_266) & ((1 << 64) - 1)
                                                                                if value_259 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_268 = value_259.get()
                                                                                _stmt_stack[-1].append(value_268)
                                                                                if value_267 < 0 or value_267 > len(value_268.cells):
                                                                                    raise PortableFault(1, None)
                                                                                for value_269 in value_268.cells[value_267:]:
                                                                                    value_269.clear()
                                                                                del value_268.cells[value_267:]
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(True)
                                                                else:
                                                                    pass
                                        value_112()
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

_linked_fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1 = False
def fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1(state, local_t2p_l6965_2c37cf1118_0, local_t2p_l6966_a5f72a6ff3_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1"
    global _linked_fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_json_ts_serializeObject_14133____338cf4aba1 = True
    with state._heap.frame(state, (local_t2p_l6965_2c37cf1118_0, local_t2p_l6966_a5f72a6ff3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l6965_2c37cf1118_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l6967_12f18bf05a_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l6965_2c37cf1118_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l6965_2c37cf1118_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = local_t2p_l6965_2c37cf1118_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                value_18 = value_14 + value_17
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6965_2c37cf1118_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                if value_21:
                    value_23 = local_t2p_l6965_2c37cf1118_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                    _stmt_stack[-1].append(value_25)
                    value_22 = value_25
                else:
                    value_26 = local_t2p_l6966_a5f72a6ff3_1.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_73e301235121.fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_22 = value_29
                local_t2p_l6968_09e75c19b5_29 = value_22
                _roots.scopes[-1].append(local_t2p_l6968_09e75c19b5_29)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l6969_9d8947053c_30 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l6965_2c37cf1118_0.get()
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
                value_36 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(123.0))
                    value_37 = len(value_35.cells)
                    value_35.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                    if value_35.capacity != value_36:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6970_b90ea2ed41_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l6970_b90ea2ed41_37
                            value_40 = local_t2p_l6968_09e75c19b5_29
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_39 < value_44
                            value_46 = value_45
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_46:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l6965_2c37cf1118_0.get()
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                value_51 = len(value_50.cells)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                value_53 = float(value_52)
                                local_t2p_l6971_5d107372f3_53 = value_53
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l6969_9d8947053c_30
                                if value_55:
                                    _stmt_stack.append([])
                                    try:
                                        value_56 = local_t2p_l6965_2c37cf1118_0.get()
                                        _stmt_stack[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                        _stmt_stack[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = value_59.capacity
                                        try:
                                            value_59.cells.append(_Cell(44.0))
                                            value_61 = len(value_59.cells)
                                            value_59.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                            if value_59.capacity != value_60:
                                                value_59.owner = object()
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
                                value_62 = local_t2p_l6965_2c37cf1118_0.get()
                                _stmt_stack[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                                value_65 = value_64 != ""
                                if value_65:
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l6965_2c37cf1118_0.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = value_69.capacity
                                        try:
                                            value_69.cells.append(_Cell(10.0))
                                            value_71 = len(value_69.cells)
                                            value_69.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                            if value_69.capacity != value_70:
                                                value_69.owner = object()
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
                                        value_72 = local_t2p_l6965_2c37cf1118_0.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l6965_2c37cf1118_0.get()
                                        _stmt_stack[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_73, value_77)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_79 = local_t2p_l6965_2c37cf1118_0.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l6968_09e75c19b5_29
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = local_t2p_l6970_b90ea2ed41_37
                                value_84 = value_83
                                if math.isnan(value_84):
                                    value_84 = 0
                                elif math.isinf(value_84):
                                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                else:
                                    value_84 = int(value_84)
                                value_85 = int(value_84) & ((1 << 64) - 1)
                                if value_85 < 0 or value_85 >= len(value_82.cells):
                                    raise PortableFault(1, None)
                                value_86 = value_82.cells[value_85].get()
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = fn_t2p_rt_json_ts_quote_10556____a5bf1caa82(state, value_80, value_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l6965_2c37cf1118_0.get()
                                _stmt_stack[-1].append(value_89)
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = value_92.capacity
                                try:
                                    value_92.cells.append(_Cell(58.0))
                                    value_94 = len(value_92.cells)
                                    value_92.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                                    if value_92.capacity != value_93:
                                        value_92.owner = object()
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
                                value_95 = local_t2p_l6965_2c37cf1118_0.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                                value_98 = value_97 != ""
                                if value_98:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l6965_2c37cf1118_0.get()
                                        _stmt_stack[-1].append(value_99)
                                        if value_99 is None:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102.capacity
                                        try:
                                            value_102.cells.append(_Cell(32.0))
                                            value_104 = len(value_102.cells)
                                            value_102.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                            if value_102.capacity != value_103:
                                                value_102.owner = object()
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
                            with _roots.heap.statement_context:
                                value_105 = local_t2p_l6965_2c37cf1118_0.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l6966_a5f72a6ff3_1.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l6968_09e75c19b5_29
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l6970_b90ea2ed41_37
                                value_113 = value_112
                                if math.isnan(value_113):
                                    value_113 = 0
                                elif math.isinf(value_113):
                                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                else:
                                    value_113 = int(value_113)
                                value_114 = int(value_113) & ((1 << 64) - 1)
                                if value_114 < 0 or value_114 >= len(value_111.cells):
                                    raise PortableFault(1, None)
                                value_115 = value_111.cells[value_114].get()
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l6966_a5f72a6ff3_1.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = local_t2p_l6968_09e75c19b5_29
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l6970_b90ea2ed41_37
                                value_123 = value_122
                                if math.isnan(value_123):
                                    value_123 = 0
                                elif math.isinf(value_123):
                                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                else:
                                    value_123 = int(value_123)
                                value_124 = int(value_123) & ((1 << 64) - 1)
                                if value_124 < 0 or value_124 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_125 = value_121.cells[value_124].get()
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_119, value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = fn_t2p_rt_json_ts_serialize_12737____e258d6d710(state, value_106, value_109, value_116, value_128)
                                if value_129:
                                    try:
                                        local_t2p_l6969_9d8947053c_30 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_130 = local_t2p_l6965_2c37cf1118_0.get()
                                                if value_130 is None:
                                                    raise PortableFault(1, None)
                                                value_131 = value_130.get()
                                                value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                                if value_132 is None:
                                                    raise PortableFault(1, None)
                                                value_133 = value_132.get()
                                                value_134 = len(value_133.cells)
                                                value_135 = int(value_134) & ((1 << 64) - 1)
                                                value_136 = float(value_135)
                                                value_137 = local_t2p_l6971_5d107372f3_53
                                                value_138 = value_136 > value_137
                                                value_139 = value_138
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_139:
                                                break
                                            try:
                                                def value_140():
                                                    nonlocal local_t2p_l6967_12f18bf05a_5, local_t2p_l6969_9d8947053c_30, local_t2p_l6970_b90ea2ed41_37, local_t2p_l6971_5d107372f3_53
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l6965_2c37cf1118_0.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        if value_141 is None:
                                                            raise PortableFault(1, None)
                                                        value_142 = value_141.get()
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                                                        _stmt_stack[-1].append(value_143)
                                                        if value_143 is None:
                                                            raise PortableFault(1, None)
                                                        value_144 = value_143.get()
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = len(value_144.cells)
                                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                                        value_147 = value_146 > 0
                                                        if value_147:
                                                            with _roots.heap.statement_context:
                                                                value_148 = local_t2p_l6965_2c37cf1118_0.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = local_t2p_l6965_2c37cf1118_0.get()
                                                                _stmt_stack[-1].append(value_151)
                                                                if value_151 is None:
                                                                    raise PortableFault(1, None)
                                                                value_152 = value_151.get()
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = (value_152._fields[0].get() if value_152._addressed & (1 << 0) else value_152._fields[0])
                                                                _stmt_stack[-1].append(value_153)
                                                                if value_153 is None:
                                                                    raise PortableFault(1, None)
                                                                value_154 = value_153.get()
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = len(value_154.cells)
                                                                value_156 = int(value_155) & ((1 << 64) - 1)
                                                                value_157 = value_156 - 1
                                                                value_158 = int(value_157) & ((1 << 64) - 1)
                                                                if value_150 is None:
                                                                    raise PortableFault(1, None)
                                                                value_159 = value_150.get()
                                                                _stmt_stack[-1].append(value_159)
                                                                if value_158 < 0 or value_158 > len(value_159.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_160 in value_159.cells[value_158:]:
                                                                    value_160.clear()
                                                                del value_159.cells[value_158:]
                                                        else:
                                                            pass
                                                value_140()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_161 = local_t2p_l6970_b90ea2ed41_37
                                value_162 = value_161 + 1.0
                                local_t2p_l6970_b90ea2ed41_37 = value_162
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
                value_163 = local_t2p_l6969_9d8947053c_30
                value_164 = value_163
                if value_163:
                    value_165 = local_t2p_l6965_2c37cf1118_0.get()
                    _stmt_stack[-1].append(value_165)
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165.get()
                    _stmt_stack[-1].append(value_166)
                    value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                    value_168 = value_167 != ""
                    value_164 = value_168
                if value_164:
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l6965_2c37cf1118_0.get()
                        _stmt_stack[-1].append(value_169)
                        if value_169 is None:
                            raise PortableFault(1, None)
                        value_170 = value_169.get()
                        _stmt_stack[-1].append(value_170)
                        value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                        _stmt_stack[-1].append(value_171)
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = value_172.capacity
                        try:
                            value_172.cells.append(_Cell(10.0))
                            value_174 = len(value_172.cells)
                            value_172.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                            if value_172.capacity != value_173:
                                value_172.owner = object()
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
                        value_175 = local_t2p_l6965_2c37cf1118_0.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l6967_12f18bf05a_5
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_176, value_178)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l6965_2c37cf1118_0.get()
                _stmt_stack[-1].append(value_180)
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180.get()
                _stmt_stack[-1].append(value_181)
                value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                _stmt_stack[-1].append(value_182)
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                _stmt_stack[-1].append(value_183)
                value_184 = value_183.capacity
                try:
                    value_183.cells.append(_Cell(125.0))
                    value_185 = len(value_183.cells)
                    value_183.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                    if value_183.capacity != value_184:
                        value_183.owner = object()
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
                value_186 = None
                try:
                    value_188 = local_t2p_l6965_2c37cf1118_0.get()
                    if value_188 is None:
                        raise PortableFault(1, None)
                    value_189 = value_188.get()
                    value_187 = value_189
                except PortableFault as value_190:
                    value_186 = value_190
                    value_187 = None
                value_191 = local_t2p_l6967_12f18bf05a_5
                if value_186 is not None:
                    raise value_186
                value_187._cell(1).value = value_191
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6 = False
def fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6(state, local_t2p_l6972_d5595a8aad_0, local_t2p_l6973_adcd372a3a_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6"
    global _linked_fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_json_ts_serializeArray_14859____0b84ab8db6 = True
    with state._heap.frame(state, (local_t2p_l6972_d5595a8aad_0, local_t2p_l6973_adcd372a3a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l6972_d5595a8aad_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l6974_bcd19508bc_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l6972_d5595a8aad_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l6972_d5595a8aad_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = local_t2p_l6972_d5595a8aad_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                value_18 = value_14 + value_17
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6973_adcd372a3a_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_21)
                local_t2p_l6975_6fe28f2349_22 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l6972_d5595a8aad_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = value_27.capacity
                try:
                    value_27.cells.append(_Cell(91.0))
                    value_29 = len(value_27.cells)
                    value_27.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                    if value_27.capacity != value_28:
                        value_27.owner = object()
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
                try:
                    local_t2p_l6976_bd283b559e_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l6976_bd283b559e_29
                            value_32 = local_t2p_l6975_6fe28f2349_22
                            value_33 = value_31 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l6976_bd283b559e_29
                                value_36 = value_35 > 0.0
                                if value_36:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l6972_d5595a8aad_0.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = value_40.capacity
                                        try:
                                            value_40.cells.append(_Cell(44.0))
                                            value_42 = len(value_40.cells)
                                            value_40.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                            if value_40.capacity != value_41:
                                                value_40.owner = object()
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
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l6972_d5595a8aad_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                value_46 = value_45 != ""
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l6972_d5595a8aad_0.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = value_50.capacity
                                        try:
                                            value_50.cells.append(_Cell(10.0))
                                            value_52 = len(value_50.cells)
                                            value_50.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                            if value_50.capacity != value_51:
                                                value_50.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l6972_d5595a8aad_0.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l6972_d5595a8aad_0.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_54, value_58)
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
                                value_60 = local_t2p_l6972_d5595a8aad_0.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l6973_adcd372a3a_1.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                with _roots.heap.scope_context:
                                    try:
                                        value_65 = local_t2p_l6976_bd283b559e_29
                                        local_t2p_l6977_e2e68f4414_65 = value_65
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_67 = local_t2p_l6977_e2e68f4414_65
                                    value_68 = value_67 == 0.0
                                    if value_68:
                                        value_69 = "0"
                                    else:
                                        value_70 = local_t2p_l6977_e2e68f4414_65
                                        value_71 = _roots.keep(_t2p_float_text(value_70, 64, "Decimal"))
                                        value_69 = value_71
                                    value_72 = _roots.keep(value_69)
                                value_73 = "" + value_72
                                value_74 = value_73 + ""
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l6973_adcd372a3a_1.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = local_t2p_l6976_bd283b559e_29
                                        local_t2p_l6978_69126d4732_79 = value_79
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_81 = local_t2p_l6978_69126d4732_79
                                    value_82 = value_81 == 0.0
                                    if value_82:
                                        value_83 = "0"
                                    else:
                                        value_84 = local_t2p_l6978_69126d4732_79
                                        value_85 = _roots.keep(_t2p_float_text(value_84, 64, "Decimal"))
                                        value_83 = value_85
                                    value_86 = _roots.keep(value_83)
                                value_87 = "" + value_86
                                value_88 = value_87 + ""
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = fn_t2p_rt_json_ts_serialize_12737____e258d6d710(state, value_61, value_64, value_75, value_91)
                                value_93 = not (value_92)
                                if value_93:
                                    with _roots.heap.statement_context:
                                        value_94 = local_t2p_l6972_d5595a8aad_0.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell("null")
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_95, value_96)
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
                                value_98 = local_t2p_l6976_bd283b559e_29
                                value_99 = value_98 + 1.0
                                local_t2p_l6976_bd283b559e_29 = value_99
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
                value_100 = local_t2p_l6975_6fe28f2349_22
                value_101 = value_100 > 0.0
                value_102 = value_101
                if value_101:
                    value_103 = local_t2p_l6972_d5595a8aad_0.get()
                    _stmt_stack[-1].append(value_103)
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103.get()
                    _stmt_stack[-1].append(value_104)
                    value_105 = (value_104._fields[2].get() if value_104._addressed & (1 << 2) else value_104._fields[2])
                    value_106 = value_105 != ""
                    value_102 = value_106
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l6972_d5595a8aad_0.get()
                        _stmt_stack[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = value_110.capacity
                        try:
                            value_110.cells.append(_Cell(10.0))
                            value_112 = len(value_110.cells)
                            value_110.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                            if value_110.capacity != value_111:
                                value_110.owner = object()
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
                        value_113 = local_t2p_l6972_d5595a8aad_0.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l6974_bcd19508bc_5
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = fn_t2p_rt_json_ts_write_10377____b974e1607c(state, value_114, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l6972_d5595a8aad_0.get()
                _stmt_stack[-1].append(value_118)
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118.get()
                _stmt_stack[-1].append(value_119)
                value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                _stmt_stack[-1].append(value_120)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.get()
                _stmt_stack[-1].append(value_121)
                value_122 = value_121.capacity
                try:
                    value_121.cells.append(_Cell(93.0))
                    value_123 = len(value_121.cells)
                    value_121.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                    if value_121.capacity != value_122:
                        value_121.owner = object()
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
                value_124 = None
                try:
                    value_126 = local_t2p_l6972_d5595a8aad_0.get()
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126.get()
                    value_125 = value_127
                except PortableFault as value_128:
                    value_124 = value_128
                    value_125 = None
                value_129 = local_t2p_l6974_bcd19508bc_5
                if value_124 is not None:
                    raise value_124
                value_125._cell(1).value = value_129
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a = False
def fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a(state, local_t2p_l6979_49ff21c225_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a"
    global _linked_fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a = True
    with state._heap.frame(state, (local_t2p_l6979_49ff21c225_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l6979_49ff21c225_0.get()
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                local_t2p_l6980_4c0f9ec891_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6980_4c0f9ec891_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 6
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l6980_4c0f9ec891_3.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9.tag != 6:
                        raise PortableFault(1, None)
                    value_10 = value_9._read(0)
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                    _stmt_stack[-1].append(value_12)
                    value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                    value_15 = value_14 == 21
                    value_8 = value_15
                if value_8:
                    try:
                        value_16 = local_t2p_l6980_4c0f9ec891_3.get()
                        if value_16.tag != 6:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                        if value_19.tag != 21:
                            raise PortableFault(1, None)
                        value_20 = value_19.cells[0].get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        local_t2p_l6980_4c0f9ec891_3.value = _storage._store_37f69ecb266d05(local_t2p_l6980_4c0f9ec891_3.value, value_21)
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
                value_22 = local_t2p_l6980_4c0f9ec891_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 3
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l6980_4c0f9ec891_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_27)
                        local_t2p_l6981_cb3f55d5c2_28 = value_28
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l6981_cb3f55d5c2_28
                        value_31 = value_30 > 10.0
                        if value_31:
                            try:
                                local_t2p_l6981_cb3f55d5c2_28 = 10.0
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
                        local_t2p_l6982_c094f62f19_31 = ""
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l6983_184f2c9a0d_32 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_34 = local_t2p_l6983_184f2c9a0d_32
                                    value_35 = local_t2p_l6981_cb3f55d5c2_28
                                    value_36 = value_34 < value_35
                                    value_37 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_37:
                                    break
                                try:
                                    try:
                                        value_38 = local_t2p_l6982_c094f62f19_31
                                        value_39 = value_38 + " "
                                        local_t2p_l6982_c094f62f19_31 = value_39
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
                                        value_40 = local_t2p_l6983_184f2c9a0d_32
                                        value_41 = value_40 + 1.0
                                        local_t2p_l6983_184f2c9a0d_32 = value_41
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
                        value_42 = local_t2p_l6982_c094f62f19_31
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
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l6980_4c0f9ec891_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                value_45 = value_44 == 4
                if value_45:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = local_t2p_l6980_4c0f9ec891_3.get()
                                    if value_46.tag != 4:
                                        raise PortableFault(1, None)
                                    value_47 = value_46._read(0)
                                    value_48 = value_47.encode('utf-16-le')
                                    def value_49(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_50 = value_49(value_48)
                                    local_t2p_l6984_71a6c35975_50 = _roots.bind(_Cell(value_50))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = _roots.keep(local_t2p_l6984_71a6c35975_50)
                                value_53 = value_52
                            local_t2p_l6985_b202c96768_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l6985_b202c96768_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l6985_b202c96768_53
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = 0.0
                            if math.isnan(value_57):
                                value_57 = 0
                            elif math.isinf(value_57):
                                value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                            else:
                                value_57 = int(value_57)
                            value_58 = int(value_57) & ((1 << 64) - 1)
                            value_59 = local_t2p_l6985_b202c96768_53
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = len(value_60.cells)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            value_63 = float(value_62)
                            value_64 = value_63 < 10.0
                            if value_64:
                                value_66 = local_t2p_l6985_b202c96768_53
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = len(value_67.cells)
                                value_69 = int(value_68) & ((1 << 64) - 1)
                                value_70 = float(value_69)
                                value_65 = value_70
                            else:
                                value_65 = 10.0
                            value_71 = value_65
                            if math.isnan(value_71):
                                value_71 = 0
                            elif math.isinf(value_71):
                                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                            else:
                                value_71 = int(value_71)
                            value_72 = int(value_71) & ((1 << 64) - 1)
                            if value_58 < 0 or value_72 < value_58 or value_72 > len(value_56.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_73 = _roots.keep(bytearray())
                            for value_74 in range(value_58, value_72):
                                value_75 = _roots.keep(value_56.cells[value_74].get())
                                if not (0 <= value_75 <= 65535) or int(value_75) != value_75:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_76 = int(value_75)
                                value_73.append(value_76 & 255)
                                value_73.append(value_76 >> 8)
                            try:
                                value_77 = value_73.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            return value_77
                        except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

_linked_fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8 = False
def fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8(state, local_t2p_l6986_9a064b9401_0, local_t2p_l6987_c64288fd3d_1, local_t2p_l6988_19d36c6327_2):
    "Generated function: fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8"
    global _linked_fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8 = True
    with state._heap.frame(state, (local_t2p_l6986_9a064b9401_0, local_t2p_l6987_c64288fd3d_1, local_t2p_l6988_19d36c6327_2,)) as _roots:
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
                                value_4 = _Vector([], 0)
                                local_t2p_l6989_dd85395728_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l6989_dd85395728_4)
                            value_7 = value_6
                        value_8 = local_t2p_l6988_19d36c6327_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_json_ts_gapOf_15475____dbdd23f42a(state, value_10)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l6990_bd1aac7f3f_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l6990_bd1aac7f3f_13)
                            value_16 = value_15
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l6991_b61803c6b0_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l6991_b61803c6b0_17)
                            value_20 = value_19
                        with _roots.heap.scope_context:
                            try:
                                value_21 = _Vector([], 0)
                                local_t2p_l6992_5c5dddea83_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l6992_5c5dddea83_21)
                            value_24 = value_23
                        value_25 = _roots.keep(Type_t2p_rt_json_ts_JsonWriter_10208____8f17b09646(value_7, "", value_11, value_12, value_16, False, value_20, value_24))
                        local_t2p_l6993_e0b9c2237d_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l6993_e0b9c2237d_25)
                    value_28 = value_27
                local_t2p_l6994_647ce1e81a_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l6987_c64288fd3d_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_32)
                if value_33:
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l6994_647ce1e81a_28.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_35 = value_37
                        except PortableFault as value_38:
                            value_34 = value_38
                            value_35 = None
                        value_39 = local_t2p_l6987_c64288fd3d_1.get()
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(3).value = _storage._store_37f69ecb266d05(value_35._cell(3).value, value_40)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l6987_c64288fd3d_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                        value_43 = value_42 == 6
                        value_44 = value_43
                        if value_43:
                            value_45 = local_t2p_l6987_c64288fd3d_1.get()
                            _stmt_stack[-1].append(value_45)
                            if value_45.tag != 6:
                                raise PortableFault(1, None)
                            value_46 = value_45._read(0)
                            _stmt_stack[-1].append(value_46)
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                            _stmt_stack[-1].append(value_48)
                            value_50 = _storage._read_tag_798546d244897c(value_48, _stmt_stack[-1])
                            value_51 = value_50 == 3
                            value_44 = value_51
                        if value_44:
                            try:
                                value_52 = None
                                try:
                                    value_54 = local_t2p_l6994_647ce1e81a_28.get()
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_53 = value_55
                                except PortableFault as value_56:
                                    value_52 = value_56
                                    value_53 = None
                                if value_52 is not None:
                                    raise value_52
                                value_53._cell(5).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l6987_c64288fd3d_1.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_59)
                                local_t2p_l6995_92e4a8e5a4_60 = value_60
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l6996_4c957b6c35_61 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_63 = local_t2p_l6996_4c957b6c35_61
                                            value_64 = local_t2p_l6995_92e4a8e5a4_60
                                            value_65 = value_63 < value_64
                                            value_66 = value_65
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_66:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l6995_92e4a8e5a4_60, local_t2p_l6996_4c957b6c35_61
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l6987_c64288fd3d_1.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = local_t2p_l6996_4c957b6c35_61
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_70, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        local_t2p_l6997_37890ae0e1_73 = _roots.bind(_Cell(value_73))
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l6997_37890ae0e1_73.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _storage._read_tag_37f69ecb266d05(value_75, _roots.operands[-1])
                                                        value_77 = value_76 == 6
                                                        value_78 = value_77
                                                        if value_77:
                                                            value_79 = local_t2p_l6997_37890ae0e1_73.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79._read(0)
                                                            _stmt_stack[-1].append(value_80)
                                                            if value_80 is None:
                                                                raise PortableFault(1, None)
                                                            value_81 = value_80.get()
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
                                                            _stmt_stack[-1].append(value_82)
                                                            value_84 = _storage._read_tag_798546d244897c(value_82, _stmt_stack[-1])
                                                            value_85 = value_84 == 21
                                                            value_78 = value_85
                                                        if value_78:
                                                            try:
                                                                value_86 = local_t2p_l6997_37890ae0e1_73.get()
                                                                if value_86.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_87 = value_86._read(0)
                                                                if value_87 is None:
                                                                    raise PortableFault(1, None)
                                                                value_88 = value_87.get()
                                                                value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                                                                if value_89.tag != 21:
                                                                    raise PortableFault(1, None)
                                                                value_90 = value_89.cells[0].get()
                                                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                                                local_t2p_l6997_37890ae0e1_73.value = _storage._store_37f69ecb266d05(local_t2p_l6997_37890ae0e1_73.value, value_91)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_92 = local_t2p_l6997_37890ae0e1_73.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _storage._read_tag_37f69ecb266d05(value_92, _roots.operands[-1])
                                                        value_94 = value_93 == 4
                                                        value_95 = value_94
                                                        if not value_94:
                                                            value_96 = local_t2p_l6997_37890ae0e1_73.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _storage._read_tag_37f69ecb266d05(value_96, _roots.operands[-1])
                                                            value_98 = value_97 == 3
                                                            value_95 = value_98
                                                        if value_95:
                                                            with _roots.heap.statement_context:
                                                                value_99 = local_t2p_l6997_37890ae0e1_73.get()
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _Cell(value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_101)
                                                                local_t2p_l6998_1208015ff1_102 = value_102
                                                            try:
                                                                local_t2p_l6999_b5b27e38ec_103 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                try:
                                                                    local_t2p_l7000_15d8fffae1_104 = 0.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_106 = local_t2p_l7000_15d8fffae1_104
                                                                            value_107 = local_t2p_l6994_647ce1e81a_28.get()
                                                                            if value_107 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_108 = value_107.get()
                                                                            value_109 = (value_108._fields[4].get() if value_108._addressed & (1 << 4) else value_108._fields[4])
                                                                            if value_109 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_110 = value_109.get()
                                                                            value_111 = len(value_110.cells)
                                                                            value_112 = int(value_111) & ((1 << 64) - 1)
                                                                            value_113 = float(value_112)
                                                                            value_114 = value_106 < value_113
                                                                            value_115 = value_114
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_115:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_116 = local_t2p_l6994_647ce1e81a_28.get()
                                                                                _stmt_stack[-1].append(value_116)
                                                                                if value_116 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_117 = value_116.get()
                                                                                _stmt_stack[-1].append(value_117)
                                                                                value_118 = (value_117._fields[4].get() if value_117._addressed & (1 << 4) else value_117._fields[4])
                                                                                _stmt_stack[-1].append(value_118)
                                                                                if value_118 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_119 = value_118.get()
                                                                                _stmt_stack[-1].append(value_119)
                                                                                value_120 = local_t2p_l7000_15d8fffae1_104
                                                                                value_121 = value_120
                                                                                if math.isnan(value_121):
                                                                                    value_121 = 0
                                                                                elif math.isinf(value_121):
                                                                                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                                                                else:
                                                                                    value_121 = int(value_121)
                                                                                value_122 = int(value_121) & ((1 << 64) - 1)
                                                                                if value_122 < 0 or value_122 >= len(value_119.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_123 = value_119.cells[value_122].get()
                                                                                value_124 = local_t2p_l6998_1208015ff1_102
                                                                                value_125 = value_123 == value_124
                                                                                if value_125:
                                                                                    try:
                                                                                        local_t2p_l6999_b5b27e38ec_103 = True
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
                                                                                value_126 = local_t2p_l7000_15d8fffae1_104
                                                                                value_127 = value_126 + 1.0
                                                                                local_t2p_l7000_15d8fffae1_104 = value_127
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
                                                                value_128 = local_t2p_l6999_b5b27e38ec_103
                                                                value_129 = not (value_128)
                                                                if value_129:
                                                                    with _roots.heap.statement_context:
                                                                        value_130 = local_t2p_l6994_647ce1e81a_28.get()
                                                                        _stmt_stack[-1].append(value_130)
                                                                        if value_130 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_131 = value_130.get()
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = (value_131._fields[4].get() if value_131._addressed & (1 << 4) else value_131._fields[4])
                                                                        _stmt_stack[-1].append(value_132)
                                                                        if value_132 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_133 = value_132.get()
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = local_t2p_l6998_1208015ff1_102
                                                                        value_135 = value_133.capacity
                                                                        try:
                                                                            value_133.cells.append(_Cell(value_134))
                                                                            value_136 = len(value_133.cells)
                                                                            value_133.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                                                                            if value_133.capacity != value_135:
                                                                                value_133.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                            value_67()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_137():
                                                nonlocal local_t2p_l6995_92e4a8e5a4_60, local_t2p_l6996_4c957b6c35_61
                                                try:
                                                    value_138 = local_t2p_l6996_4c957b6c35_61
                                                    value_139 = value_138 + 1.0
                                                    local_t2p_l6996_4c957b6c35_61 = value_139
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_137()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_140)
                local_t2p_l7001_984a72f9a4_140 = value_140
                _roots.scopes[-1].append(local_t2p_l7001_984a72f9a4_140)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l7001_984a72f9a4_140
                value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("")
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l6986_9a064b9401_0.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_144, value_145, value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l6994_647ce1e81a_28.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l7001_984a72f9a4_140
                value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("")
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l6986_9a064b9401_0.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = fn_t2p_rt_json_ts_serialize_12737____e258d6d710(state, value_151, value_154, value_155, value_158)
                value_160 = not (value_159)
                if value_160:
                    try:
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_161)
                        return value_161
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
                value_162 = local_t2p_l6994_647ce1e81a_28.get()
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                _stmt_stack[-1].append(value_164)
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                _stmt_stack[-1].append(value_165)
                value_166 = 0.0
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                value_168 = local_t2p_l6994_647ce1e81a_28.get()
                _stmt_stack[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _stmt_stack[-1].append(value_169)
                value_170 = (value_169._fields[0].get() if value_169._addressed & (1 << 0) else value_169._fields[0])
                _stmt_stack[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = len(value_171.cells)
                value_173 = int(value_172) & ((1 << 64) - 1)
                value_174 = float(value_173)
                value_175 = value_174
                if math.isnan(value_175):
                    value_175 = 0
                elif math.isinf(value_175):
                    value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                else:
                    value_175 = int(value_175)
                value_176 = int(value_175) & ((1 << 64) - 1)
                if value_167 < 0 or value_176 < value_167 or value_176 > len(value_165.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_177 = _roots.keep(bytearray())
                for value_178 in range(value_167, value_176):
                    value_179 = _roots.keep(value_165.cells[value_178].get())
                    if not (0 <= value_179 <= 65535) or int(value_179) != value_179:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_180 = int(value_179)
                    value_177.append(value_180 & 255)
                    value_177.append(value_180 >> 8)
                try:
                    value_181 = value_177.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_182 = value_181
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_182,))
                _stmt_stack[-1].append(value_183)
                _roots.operands[0].append(value_183)
                return value_183
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63 = False
def fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63(state, local_t2p_l7002_6da9b845d9_0, local_t2p_l7003_dacd394b32_1):
    "Generated function: fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63"
    global _linked_fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63 = True
    with state._heap.frame(state, (local_t2p_l7002_6da9b845d9_0, local_t2p_l7003_dacd394b32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7003_dacd394b32_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l7003_dacd394b32_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = 0.0
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                local_t2p_l7004_3db24874a7_16 = value_9
                _roots.scopes[-1].append(local_t2p_l7004_3db24874a7_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l7003_dacd394b32_1.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 > 1.0
                if value_23:
                    value_25 = local_t2p_l7003_dacd394b32_1.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = 1.0
                    if math.isnan(value_27):
                        value_27 = 0
                    elif math.isinf(value_27):
                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                    else:
                        value_27 = int(value_27)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    if value_28 < 0 or value_28 >= len(value_26.cells):
                        raise PortableFault(1, None)
                    value_29 = value_26.cells[value_28].get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_24 = value_30
                else:
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_31)
                    value_24 = value_31
                local_t2p_l7005_e747a543f4_31 = value_24
                _roots.scopes[-1].append(local_t2p_l7005_e747a543f4_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l7003_dacd394b32_1.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_37 > 2.0
                if value_38:
                    value_40 = local_t2p_l7003_dacd394b32_1.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = 2.0
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    if value_43 < 0 or value_43 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_44 = value_41.cells[value_43].get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                    _stmt_stack[-1].append(value_45)
                    value_39 = value_45
                else:
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_46)
                    value_39 = value_46
                local_t2p_l7006_9767f9c87b_46 = value_39
                _roots.scopes[-1].append(local_t2p_l7006_9767f9c87b_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l7004_3db24874a7_16
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7005_e747a543f4_31
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7006_9767f9c87b_46
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = fn_t2p_rt_json_ts_jsJsonStringify_16023____a9902a24d8(state, value_50, value_53, value_56)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb = False
def fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb(state):
    "Generated function: fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb"
    global _linked_fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_json_ts_jsJsonGlobal_17529____1b1b9f79fb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l7007_37ec985d66_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l7007_37ec985d66_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l7007_37ec985d66_4
                            value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                            value_8 = value_7 == 6
                            if value_8:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l7007_37ec985d66_4
                                    if value_9.tag != 6:
                                        raise PortableFault(1, None)
                                    value_10 = value_9._read(0)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell("parse")
                                    _stmt_stack[-1].append(value_12)
                                    def value_13():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_13()
                                        return _Function(fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonParse_9966____0a0771d9cc), (state, ))
                                    value_14 = _roots.keep(value_13())
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_11, value_12, value_15)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l7007_37ec985d66_4
                                    if value_17.tag != 6:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("stringify")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonStringify_17152____0006911d63), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = local_t2p_l7007_37ec985d66_4
                            value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                            value_27 = value_26 == 6
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l7007_37ec985d66_4
                                    if value_28.tag != 6:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_30, value_31)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_33 = local_t2p_l7007_37ec985d66_4
                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                            state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d.value, value_34)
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
                value_35 = state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d.get()
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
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

_linked_fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5 = False
def fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5(state):
    "Generated function: fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5"
    global _linked_fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_json_ts_hexDigits_10515___initial_fe8f138b7b(state) -> str:
    "Generated function: fn_t2p_rt_json_ts_hexDigits_10515___initial_fe8f138b7b"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "0123456789abcdef"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_9e38163fb6(state):
    "Generated function: fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_9e38163fb6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_json_ts_jsonGlobalCache_909___ini_c7152dc1d5(state)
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

def fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_e484a51bec(state) -> str:
    "Generated function: fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_e484a51bec"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_json_ts_hexDigits_10515___initial_fe8f138b7b(state)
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
