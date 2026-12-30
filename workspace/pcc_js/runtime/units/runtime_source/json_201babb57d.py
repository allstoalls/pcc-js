# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_RecordFields):
    "Source record: t2p_u7432705f72745f6a736f6e5f7473_s4a736f6e53746174655f31303238"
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

class Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_RecordFields):
    "Source record: t2p_u7432705f72745f6a736f6e5f7473_s4a736f6e5772697465725f3130333035"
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

def fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2) -> str:
    "Generated function: fn_t2p_rt_json_ts_text_1101____b3b300fb7b"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l0_f2d30b3280_0.get()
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
                value_8 = local_t2p_l1_135d58562b_1.get()
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = local_t2p_l2_2f5406a576_2.get()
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

def fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c(state, local_t2p_l3_4724bf89c3_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3_4724bf89c3_0.get()
            value_3 = value_2 == 32.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l3_4724bf89c3_0.get()
                value_6 = value_5 == 9.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l3_4724bf89c3_0.get()
                value_9 = value_8 == 10.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l3_4724bf89c3_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3_4724bf89c3_0, _leaf_result))

def fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, local_t2p_l4_683efe3e44_0) -> None:
    "Generated function: fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a"
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_2)
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                        value_5 = local_t2p_l4_683efe3e44_0.get()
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
                            value_14 = local_t2p_l4_683efe3e44_0.get()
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
                            value_18 = local_t2p_l4_683efe3e44_0.get()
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
                            value_25 = fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c(state, value_24)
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
                                value_29 = local_t2p_l4_683efe3e44_0.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_28 = value_30
                            except PortableFault as value_31:
                                value_27 = value_31
                                value_28 = None
                            value_32 = local_t2p_l4_683efe3e44_0.get()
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

def fn_t2p_rt_json_ts_location_1515____e017b904db(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> str:
    "Generated function: fn_t2p_rt_json_ts_location_1515____e017b904db"
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l7_cf2c831fd4_2 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l8_73d7c64049_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9_48b1474cb7_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l9_48b1474cb7_4
                            value_7 = local_t2p_l6_67104717c4_1.get()
                            value_8 = value_6 < value_7
                            value_9 = value_8
                            if value_8:
                                value_10 = local_t2p_l9_48b1474cb7_4
                                value_11 = local_t2p_l5_b0cb50bf84_0.get()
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
                                value_20 = local_t2p_l5_b0cb50bf84_0.get()
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = local_t2p_l9_48b1474cb7_4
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
                                local_t2p_l10_bfb1783f2d_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l10_bfb1783f2d_27
                                value_30 = value_29 == 13.0
                                value_31 = value_30
                                if value_30:
                                    value_32 = local_t2p_l9_48b1474cb7_4
                                    value_33 = value_32 + 1.0
                                    value_34 = local_t2p_l6_67104717c4_1.get()
                                    value_35 = value_33 < value_34
                                    value_31 = value_35
                                value_36 = value_31
                                if value_31:
                                    value_37 = local_t2p_l5_b0cb50bf84_0.get()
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
                                    value_41 = local_t2p_l9_48b1474cb7_4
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
                                        value_47 = local_t2p_l9_48b1474cb7_4
                                        value_48 = value_47 + 1.0
                                        local_t2p_l9_48b1474cb7_4 = value_48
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
                                value_49 = local_t2p_l10_bfb1783f2d_27
                                value_50 = value_49 == 13.0
                                value_51 = value_50
                                if not value_50:
                                    value_52 = local_t2p_l10_bfb1783f2d_27
                                    value_53 = value_52 == 10.0
                                    value_51 = value_53
                                if value_51:
                                    try:
                                        value_54 = local_t2p_l7_cf2c831fd4_2
                                        value_55 = value_54 + 1.0
                                        local_t2p_l7_cf2c831fd4_2 = value_55
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_56 = local_t2p_l9_48b1474cb7_4
                                        value_57 = value_56 + 1.0
                                        local_t2p_l8_73d7c64049_3 = value_57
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
                                value_58 = local_t2p_l9_48b1474cb7_4
                                value_59 = value_58 + 1.0
                                local_t2p_l9_48b1474cb7_4 = value_59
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
                        value_60 = local_t2p_l7_cf2c831fd4_2
                        local_t2p_l11_3de17e38ad_60 = value_60
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l11_3de17e38ad_60
                    value_63 = value_62 == 0.0
                    if value_63:
                        value_64 = "0"
                    else:
                        value_65 = local_t2p_l11_3de17e38ad_60
                        value_66 = _roots.keep(_t2p_float_text(value_65, 64, "Decimal"))
                        value_64 = value_66
                    value_67 = _roots.keep(value_64)
                value_68 = "(line " + value_67
                with _roots.heap.scope_context:
                    try:
                        value_69 = local_t2p_l6_67104717c4_1.get()
                        value_70 = local_t2p_l8_73d7c64049_3
                        value_71 = value_69 - value_70
                        value_72 = value_71 + 1.0
                        local_t2p_l12_ce5cecb714_72 = value_72
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l12_ce5cecb714_72
                    value_75 = value_74 == 0.0
                    if value_75:
                        value_76 = "0"
                    else:
                        value_77 = local_t2p_l12_ce5cecb714_72
                        value_78 = _roots.keep(_t2p_float_text(value_77, 64, "Decimal"))
                        value_76 = value_78
                    value_79 = _roots.keep(value_76)
                value_80 = value_79 + ")"
                value_81 = " column " + value_80
                value_82 = value_68 + value_81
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

_linked_fn_t2p_rt_json_ts_fail_1898____d300831b24 = False
def fn_t2p_rt_json_ts_fail_1898____d300831b24(state, local_t2p_l13_7c5e0b83ce_0):
    "Generated function: fn_t2p_rt_json_ts_fail_1898____d300831b24"
    global _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l13_7c5e0b83ce_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_7)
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

def fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2):
    "Generated function: fn_t2p_rt_json_ts_failPos_2093____a878f17abf"
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l15_c11a0aeb31_1.get()
                value_5 = value_4 + " in JSON at position "
                value_6 = "" + value_5
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l16_0ee134e0ea_2.get()
                        local_t2p_l17_abcbcd630c_7 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l17_abcbcd630c_7
                    value_10 = value_9 == 0.0
                    if value_10:
                        value_11 = "0"
                    else:
                        value_12 = local_t2p_l17_abcbcd630c_7
                        value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                        value_11 = value_13
                    value_14 = _roots.keep(value_11)
                value_15 = value_14 + " "
                value_16 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l16_0ee134e0ea_2.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_json_ts_location_1515____e017b904db(state, value_17, value_19)
                value_21 = value_20 + ""
                value_22 = value_15 + value_21
                value_23 = value_6 + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_24)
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

def fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1(state, local_t2p_l18_8601e4b9fd_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l18_8601e4b9fd_0.get()
            value_3 = value_2 == "undefined"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l18_8601e4b9fd_0.get()
                value_6 = value_5 == "NaN"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l18_8601e4b9fd_0.get()
                value_9 = value_8 == "Infinity"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l18_8601e4b9fd_0.get()
                value_12 = value_11 == "[object Object]"
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l18_8601e4b9fd_0, _leaf_result))

def fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2):
    "Generated function: fn_t2p_rt_json_ts_unexpected_2468____b67e19737d"
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21_5df930dc86_2.get()
                value_5 = value_4 == "after JSON"
                if value_5:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l20_414de710bd_1.get()
                                local_t2p_l22_ac72df1520_6 = value_6
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = local_t2p_l22_ac72df1520_6
                            value_9 = value_8 == 0.0
                            if value_9:
                                value_10 = "0"
                            else:
                                value_11 = local_t2p_l22_ac72df1520_6
                                value_12 = _roots.keep(_t2p_float_text(value_11, 64, "Decimal"))
                                value_10 = value_12
                            value_13 = _roots.keep(value_10)
                        value_14 = "Unexpected non-whitespace character after JSON at position " + value_13
                        value_15 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l20_414de710bd_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = fn_t2p_rt_json_ts_location_1515____e017b904db(state, value_16, value_18)
                        value_20 = value_19 + ""
                        value_21 = " " + value_20
                        value_22 = value_14 + value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_23)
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
                value_25 = local_t2p_l21_5df930dc86_2.get()
                value_26 = value_25 != ""
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l21_5df930dc86_2.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l20_414de710bd_1.get()
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_28, value_30, value_32)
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
                value_34 = local_t2p_l20_414de710bd_1.get()
                value_35 = local_t2p_l19_4c1a73dcb3_0.get()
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
                        value_44 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_43)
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
                value_45 = local_t2p_l19_4c1a73dcb3_0.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = local_t2p_l20_414de710bd_1.get()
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
                local_t2p_l23_70c7383ef8_52 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l23_70c7383ef8_52
                value_55 = value_54 == 34.0
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("Unexpected string")
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l20_414de710bd_1.get()
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_57, value_58, value_60)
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
                value_62 = local_t2p_l23_70c7383ef8_52
                value_63 = value_62 == 45.0
                value_64 = value_63
                if not value_63:
                    value_65 = local_t2p_l23_70c7383ef8_52
                    value_66 = value_65 >= 48.0
                    value_67 = value_66
                    if value_66:
                        value_68 = local_t2p_l23_70c7383ef8_52
                        value_69 = value_68 <= 57.0
                        value_67 = value_69
                    value_64 = value_67
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("Unexpected number")
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l20_414de710bd_1.get()
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_71, value_72, value_74)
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
                value_76 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_81)
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                        value_84 = value_83 + "\" is not valid JSON"
                        value_85 = "\"" + value_84
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_86)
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
                value_88 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l20_414de710bd_1.get()
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l20_414de710bd_1.get()
                value_93 = value_92 + 1.0
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_89, value_91, value_94)
                local_t2p_l24_80c640f929_95 = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l19_4c1a73dcb3_0.get()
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
                local_t2p_l25_e68f9c066f_103 = value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l25_e68f9c066f_103
                value_106 = value_105 <= 21.0
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l24_80c640f929_95
                        value_108 = "Unexpected token '" + value_107
                        value_109 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = (value_110._fields[2].get() if value_110._addressed & (1 << 2) else value_110._fields[2])
                        value_112 = value_111 + "\" is not valid JSON"
                        value_113 = "', \"" + value_112
                        value_114 = value_108 + value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_115)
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
                value_117 = local_t2p_l20_414de710bd_1.get()
                value_118 = value_117 < 10.0
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l24_80c640f929_95
                        value_120 = "Unexpected token '" + value_119
                        value_121 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(0.0)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l20_414de710bd_1.get()
                        value_125 = value_124 + 10.0
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_122, value_123, value_126)
                        value_128 = value_127 + "\"... is not valid JSON"
                        value_129 = "', \"" + value_128
                        value_130 = value_120 + value_129
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_131)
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
                value_133 = local_t2p_l20_414de710bd_1.get()
                value_134 = local_t2p_l25_e68f9c066f_103
                value_135 = value_134 - 10.0
                value_136 = value_133 < value_135
                if value_136:
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l24_80c640f929_95
                        value_138 = "Unexpected token '" + value_137
                        value_139 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = local_t2p_l20_414de710bd_1.get()
                        value_142 = value_141 - 10.0
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l20_414de710bd_1.get()
                        value_145 = value_144 + 10.0
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_140, value_143, value_146)
                        value_148 = value_147 + "\"... is not valid JSON"
                        value_149 = "', ...\"" + value_148
                        value_150 = value_138 + value_149
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_151)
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
                value_153 = local_t2p_l24_80c640f929_95
                value_154 = "Unexpected token '" + value_153
                value_155 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l20_414de710bd_1.get()
                value_158 = value_157 - 10.0
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l25_e68f9c066f_103
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_156, value_159, value_161)
                value_163 = value_162 + "\" is not valid JSON"
                value_164 = "', ...\"" + value_163
                value_165 = value_154 + value_164
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_166)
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

def fn_t2p_rt_json_ts_at_3579____b98e631b41(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1) -> bool:
    "Generated function: fn_t2p_rt_json_ts_at_3579____b98e631b41"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l26_3953cfda15_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = local_t2p_l26_3953cfda15_0.get()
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
                value_15 = local_t2p_l26_3953cfda15_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = local_t2p_l26_3953cfda15_0.get()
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
                value_25 = local_t2p_l27_bbe1d21ecf_1.get()
                value_26 = value_24 == value_25
                value_14 = value_26
            _leaf_result = value_14
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _leaf_result))

def fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2):
    "Generated function: fn_t2p_rt_json_ts_literal_3691____47873a96bc"
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l29_4c5d1997b2_1.get()
                        value_5 = value_4.encode('utf-16-le')
                        def value_6(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_7 = value_6(value_5)
                        local_t2p_l31_c45a39a612_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l31_c45a39a612_7)
                    value_10 = value_9
                local_t2p_l32_adacdc6612_10 = value_10
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l33_2273933e52_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l33_2273933e52_11
                            value_14 = local_t2p_l32_adacdc6612_10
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
                                value_21 = local_t2p_l28_fa5f01525c_0.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                value_24 = local_t2p_l28_fa5f01525c_0.get()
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
                                    value_33 = local_t2p_l28_fa5f01525c_0.get()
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
                                    value_37 = local_t2p_l28_fa5f01525c_0.get()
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
                                    value_43 = local_t2p_l32_adacdc6612_10
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l33_2273933e52_11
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
                                        value_50 = local_t2p_l28_fa5f01525c_0.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l28_fa5f01525c_0.get()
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
                                        value_57 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_51, value_55, value_56)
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
                                    value_60 = local_t2p_l28_fa5f01525c_0.get()
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    value_59 = value_61
                                except PortableFault as value_62:
                                    value_58 = value_62
                                    value_59 = None
                                value_63 = local_t2p_l28_fa5f01525c_0.get()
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
                                value_67 = local_t2p_l33_2273933e52_11
                                value_68 = value_67 + 1.0
                                local_t2p_l33_2273933e52_11 = value_68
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
                value_69 = local_t2p_l30_f4b3324412_2.get()
                _roots.operands[0].append(value_69)
                return value_69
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

def fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, local_t2p_l34_ff37ecc8ca_0) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l34_ff37ecc8ca_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l34_ff37ecc8ca_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l34_ff37ecc8ca_0, _leaf_result))

_linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2 = False
def fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2(state, local_t2p_l35_b2aa569bbd_0):
    "Generated function: fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2"
    global _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l35_b2aa569bbd_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                local_t2p_l36_817f2a98e4_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(45.0)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_7, value_8)
                if value_9:
                    try:
                        value_10 = None
                        try:
                            value_12 = local_t2p_l35_b2aa569bbd_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_11 = value_13
                        except PortableFault as value_14:
                            value_10 = value_14
                            value_11 = None
                        value_15 = local_t2p_l35_b2aa569bbd_0.get()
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
                        value_19 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        value_22 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_31 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_35 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_42 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_41)
                            value_43 = not (value_42)
                            value_30 = value_43
                        if value_30:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("No number after minus sign")
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_45, value_46, value_50)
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
                value_52 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(48.0)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_53, value_54)
                if value_55:
                    try:
                        value_56 = None
                        try:
                            value_58 = local_t2p_l35_b2aa569bbd_0.get()
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            value_57 = value_59
                        except PortableFault as value_60:
                            value_56 = value_60
                            value_57 = None
                        value_61 = local_t2p_l35_b2aa569bbd_0.get()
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
                        value_65 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                        value_68 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_77 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_81 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_88 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_87)
                            value_76 = value_88
                        if value_76:
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell("Unexpected number")
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_92)
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_90, value_91, value_95)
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
                                value_97 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                value_100 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_109 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_113 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_120 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_119)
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
                                        value_124 = local_t2p_l35_b2aa569bbd_0.get()
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        value_123 = value_125
                                    except PortableFault as value_126:
                                        value_122 = value_126
                                        value_123 = None
                                    value_127 = local_t2p_l35_b2aa569bbd_0.get()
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
                value_131 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(46.0)
                _stmt_stack[-1].append(value_133)
                value_134 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_132, value_133)
                if value_134:
                    try:
                        value_135 = None
                        try:
                            value_137 = local_t2p_l35_b2aa569bbd_0.get()
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137.get()
                            value_136 = value_138
                        except PortableFault as value_139:
                            value_135 = value_139
                            value_136 = None
                        value_140 = local_t2p_l35_b2aa569bbd_0.get()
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
                        value_144 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_144)
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                        value_147 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_156 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_160 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_167 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_166)
                            value_168 = not (value_167)
                            value_155 = value_168
                        if value_155:
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell("Unterminated fractional number")
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_172)
                                if value_172 is None:
                                    raise PortableFault(1, None)
                                value_173 = value_172.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = (value_173._fields[1].get() if value_173._addressed & (1 << 1) else value_173._fields[1])
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_170, value_171, value_175)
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
                                value_177 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_177)
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                value_180 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_189 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_193 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_200 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_199)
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
                                        value_204 = local_t2p_l35_b2aa569bbd_0.get()
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_203 = value_205
                                    except PortableFault as value_206:
                                        value_202 = value_206
                                        value_203 = None
                                    value_207 = local_t2p_l35_b2aa569bbd_0.get()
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
                value_211 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(101.0)
                _stmt_stack[-1].append(value_213)
                value_214 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_212, value_213)
                value_215 = value_214
                if not value_214:
                    value_216 = local_t2p_l35_b2aa569bbd_0.get()
                    _stmt_stack[-1].append(value_216)
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = _Cell(69.0)
                    _stmt_stack[-1].append(value_218)
                    value_219 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_217, value_218)
                    value_215 = value_219
                if value_215:
                    try:
                        value_220 = None
                        try:
                            value_222 = local_t2p_l35_b2aa569bbd_0.get()
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222.get()
                            value_221 = value_223
                        except PortableFault as value_224:
                            value_220 = value_224
                            value_221 = None
                        value_225 = local_t2p_l35_b2aa569bbd_0.get()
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
                        value_229 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(43.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_230, value_231)
                        value_233 = value_232
                        if not value_232:
                            value_234 = local_t2p_l35_b2aa569bbd_0.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(45.0)
                            _stmt_stack[-1].append(value_236)
                            value_237 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_235, value_236)
                            value_233 = value_237
                        if value_233:
                            try:
                                value_238 = None
                                try:
                                    value_240 = local_t2p_l35_b2aa569bbd_0.get()
                                    if value_240 is None:
                                        raise PortableFault(1, None)
                                    value_241 = value_240.get()
                                    value_239 = value_241
                                except PortableFault as value_242:
                                    value_238 = value_242
                                    value_239 = None
                                value_243 = local_t2p_l35_b2aa569bbd_0.get()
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
                        value_247 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_247)
                        if value_247 is None:
                            raise PortableFault(1, None)
                        value_248 = value_247.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = (value_248._fields[1].get() if value_248._addressed & (1 << 1) else value_248._fields[1])
                        value_250 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_259 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_263 = local_t2p_l35_b2aa569bbd_0.get()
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
                            value_270 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_269)
                            value_271 = not (value_270)
                            value_258 = value_271
                        if value_258:
                            _stmt_stack.append([])
                            try:
                                value_272 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell("Exponent part is missing a number")
                                _stmt_stack[-1].append(value_274)
                                value_275 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_275)
                                if value_275 is None:
                                    raise PortableFault(1, None)
                                value_276 = value_275.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_273, value_274, value_278)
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
                                value_280 = local_t2p_l35_b2aa569bbd_0.get()
                                _stmt_stack[-1].append(value_280)
                                if value_280 is None:
                                    raise PortableFault(1, None)
                                value_281 = value_280.get()
                                _stmt_stack[-1].append(value_281)
                                value_282 = (value_281._fields[1].get() if value_281._addressed & (1 << 1) else value_281._fields[1])
                                value_283 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_292 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_296 = local_t2p_l35_b2aa569bbd_0.get()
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
                                    value_303 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_302)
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
                                        value_307 = local_t2p_l35_b2aa569bbd_0.get()
                                        if value_307 is None:
                                            raise PortableFault(1, None)
                                        value_308 = value_307.get()
                                        value_306 = value_308
                                    except PortableFault as value_309:
                                        value_305 = value_309
                                        value_306 = None
                                    value_310 = local_t2p_l35_b2aa569bbd_0.get()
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
                value_314 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = local_t2p_l36_817f2a98e4_4
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_318)
                if value_318 is None:
                    raise PortableFault(1, None)
                value_319 = value_318.get()
                _stmt_stack[-1].append(value_319)
                value_320 = (value_319._fields[1].get() if value_319._addressed & (1 << 1) else value_319._fields[1])
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_315, value_317, value_321)
                if not _t2p_decimal_literal(value_322):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_323 = float(value_322)
                value_324 = value_323
                value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_324,))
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

def fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83(state, local_t2p_l37_91a9f6584d_0) -> float:
    "Generated function: fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83"
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l37_91a9f6584d_0.get()
                value_3 = value_2 >= 48.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l37_91a9f6584d_0.get()
                    value_6 = value_5 <= 57.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l37_91a9f6584d_0.get()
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
                value_9 = local_t2p_l37_91a9f6584d_0.get()
                value_10 = value_9 >= 97.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l37_91a9f6584d_0.get()
                    value_13 = value_12 <= 102.0
                    value_11 = value_13
                if value_11:
                    try:
                        value_14 = local_t2p_l37_91a9f6584d_0.get()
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
                value_17 = local_t2p_l37_91a9f6584d_0.get()
                value_18 = value_17 >= 65.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l37_91a9f6584d_0.get()
                    value_21 = value_20 <= 70.0
                    value_19 = value_21
                if value_19:
                    try:
                        value_22 = local_t2p_l37_91a9f6584d_0.get()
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

_linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec = False
def fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, local_t2p_l38_1ba6fabe56_0):
    "Generated function: fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec"
    global _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l38_1ba6fabe56_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l38_1ba6fabe56_0.get()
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
                        local_t2p_l39_f5e4bdac94_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l39_f5e4bdac94_11)
                    value_14 = value_13
                local_t2p_l40_8779ef86a9_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = local_t2p_l38_1ba6fabe56_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                value_20 = local_t2p_l38_1ba6fabe56_0.get()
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
                                        value_28 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell("Unterminated string")
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_29, value_30, value_34)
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
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _roots.operands[0].append(value_36)
                                        return value_36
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
                                value_37 = local_t2p_l38_1ba6fabe56_0.get()
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_41 = local_t2p_l38_1ba6fabe56_0.get()
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_40.cells[value_45].get()
                                local_t2p_l41_2e65edf862_46 = value_46
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l41_2e65edf862_46
                                value_49 = value_48 == 34.0
                                if value_49:
                                    try:
                                        value_50 = None
                                        try:
                                            value_52 = local_t2p_l38_1ba6fabe56_0.get()
                                            if value_52 is None:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.get()
                                            value_51 = value_53
                                        except PortableFault as value_54:
                                            value_50 = value_54
                                            value_51 = None
                                        value_55 = local_t2p_l38_1ba6fabe56_0.get()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_59 = local_t2p_l40_8779ef86a9_14.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00(state, value_60)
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
                                value_62 = local_t2p_l41_2e65edf862_46
                                value_63 = value_62 < 32.0
                                if value_63:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("Bad control character in string literal")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_65, value_66, value_70)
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
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                                value_73 = local_t2p_l41_2e65edf862_46
                                value_74 = value_73 != 92.0
                                if value_74:
                                    _stmt_stack.append([])
                                    try:
                                        value_75 = local_t2p_l40_8779ef86a9_14.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l41_2e65edf862_46
                                        value_78 = value_76.capacity
                                        try:
                                            value_76.cells.append(_Cell(value_77))
                                            value_79 = len(value_76.cells)
                                            value_76.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                            if value_76.capacity != value_78:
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
                                    try:
                                        value_80 = None
                                        try:
                                            value_82 = local_t2p_l38_1ba6fabe56_0.get()
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            value_81 = value_83
                                        except PortableFault as value_84:
                                            value_80 = value_84
                                            value_81 = None
                                        value_85 = local_t2p_l38_1ba6fabe56_0.get()
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                                        value_88 = value_87 + 1.0
                                        if value_80 is not None:
                                            raise value_80
                                        value_81._cell(1).value = value_88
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
                                value_89 = None
                                try:
                                    value_91 = local_t2p_l38_1ba6fabe56_0.get()
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    value_90 = value_92
                                except PortableFault as value_93:
                                    value_89 = value_93
                                    value_90 = None
                                value_94 = local_t2p_l38_1ba6fabe56_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l38_1ba6fabe56_0.get()
                                _stmt_stack[-1].append(value_98)
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                                value_101 = local_t2p_l38_1ba6fabe56_0.get()
                                _stmt_stack[-1].append(value_101)
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                _stmt_stack[-1].append(value_103)
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = len(value_104.cells)
                                value_106 = int(value_105) & ((1 << 64) - 1)
                                value_107 = float(value_106)
                                value_108 = value_100 >= value_107
                                if value_108:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell("Unterminated string")
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l38_1ba6fabe56_0.get()
                                        _stmt_stack[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_110, value_111, value_115)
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
                                    try:
                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _roots.operands[0].append(value_117)
                                        return value_117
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
                                value_118 = local_t2p_l38_1ba6fabe56_0.get()
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118.get()
                                value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                value_122 = local_t2p_l38_1ba6fabe56_0.get()
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                                value_125 = value_124
                                if math.isnan(value_125):
                                    value_125 = 0
                                elif math.isinf(value_125):
                                    value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                else:
                                    value_125 = int(value_125)
                                value_126 = int(value_125) & ((1 << 64) - 1)
                                if value_126 < 0 or value_126 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_127 = value_121.cells[value_126].get()
                                local_t2p_l42_cf6373f4d7_127 = value_127
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_129 = local_t2p_l42_cf6373f4d7_127
                                value_130 = value_129 == 34.0
                                value_131 = value_130
                                if not value_130:
                                    value_132 = local_t2p_l42_cf6373f4d7_127
                                    value_133 = value_132 == 92.0
                                    value_131 = value_133
                                value_134 = value_131
                                if not value_131:
                                    value_135 = local_t2p_l42_cf6373f4d7_127
                                    value_136 = value_135 == 47.0
                                    value_134 = value_136
                                if value_134:
                                    _stmt_stack.append([])
                                    try:
                                        value_137 = local_t2p_l40_8779ef86a9_14.get()
                                        _stmt_stack[-1].append(value_137)
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_138 = value_137.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = local_t2p_l42_cf6373f4d7_127
                                        value_140 = value_138.capacity
                                        try:
                                            value_138.cells.append(_Cell(value_139))
                                            value_141 = len(value_138.cells)
                                            value_138.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                                            if value_138.capacity != value_140:
                                                value_138.owner = object()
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
                                        value_142 = local_t2p_l42_cf6373f4d7_127
                                        value_143 = value_142 == 98.0
                                        if value_143:
                                            def value_144():
                                                nonlocal local_t2p_l41_2e65edf862_46, local_t2p_l42_cf6373f4d7_127
                                                with _roots.heap.statement_context:
                                                    value_145 = local_t2p_l40_8779ef86a9_14.get()
                                                    _stmt_stack[-1].append(value_145)
                                                    if value_145 is None:
                                                        raise PortableFault(1, None)
                                                    value_146 = value_145.get()
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = value_146.capacity
                                                    try:
                                                        value_146.cells.append(_Cell(8.0))
                                                        value_148 = len(value_146.cells)
                                                        value_146.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                                                        if value_146.capacity != value_147:
                                                            value_146.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_144()
                                        else:
                                            def value_149():
                                                nonlocal local_t2p_l41_2e65edf862_46, local_t2p_l42_cf6373f4d7_127
                                                with _roots.heap.statement_context:
                                                    value_150 = local_t2p_l42_cf6373f4d7_127
                                                    value_151 = value_150 == 102.0
                                                    if value_151:
                                                        with _roots.heap.statement_context:
                                                            value_152 = local_t2p_l40_8779ef86a9_14.get()
                                                            _stmt_stack[-1].append(value_152)
                                                            if value_152 is None:
                                                                raise PortableFault(1, None)
                                                            value_153 = value_152.get()
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = value_153.capacity
                                                            try:
                                                                value_153.cells.append(_Cell(12.0))
                                                                value_155 = len(value_153.cells)
                                                                value_153.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
                                                                if value_153.capacity != value_154:
                                                                    value_153.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_156 = local_t2p_l42_cf6373f4d7_127
                                                            value_157 = value_156 == 110.0
                                                            if value_157:
                                                                with _roots.heap.statement_context:
                                                                    value_158 = local_t2p_l40_8779ef86a9_14.get()
                                                                    _stmt_stack[-1].append(value_158)
                                                                    if value_158 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_159 = value_158.get()
                                                                    _stmt_stack[-1].append(value_159)
                                                                    value_160 = value_159.capacity
                                                                    try:
                                                                        value_159.cells.append(_Cell(10.0))
                                                                        value_161 = len(value_159.cells)
                                                                        value_159.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                                                                        if value_159.capacity != value_160:
                                                                            value_159.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_162 = local_t2p_l42_cf6373f4d7_127
                                                                    value_163 = value_162 == 114.0
                                                                    if value_163:
                                                                        with _roots.heap.statement_context:
                                                                            value_164 = local_t2p_l40_8779ef86a9_14.get()
                                                                            _stmt_stack[-1].append(value_164)
                                                                            if value_164 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_165 = value_164.get()
                                                                            _stmt_stack[-1].append(value_165)
                                                                            value_166 = value_165.capacity
                                                                            try:
                                                                                value_165.cells.append(_Cell(13.0))
                                                                                value_167 = len(value_165.cells)
                                                                                value_165.capacity = value_166 if value_167 <= value_166 else max(value_167, max(1, value_166 * 2))
                                                                                if value_165.capacity != value_166:
                                                                                    value_165.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_168 = local_t2p_l42_cf6373f4d7_127
                                                                            value_169 = value_168 == 116.0
                                                                            if value_169:
                                                                                with _roots.heap.statement_context:
                                                                                    value_170 = local_t2p_l40_8779ef86a9_14.get()
                                                                                    _stmt_stack[-1].append(value_170)
                                                                                    if value_170 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_171 = value_170.get()
                                                                                    _stmt_stack[-1].append(value_171)
                                                                                    value_172 = value_171.capacity
                                                                                    try:
                                                                                        value_171.cells.append(_Cell(9.0))
                                                                                        value_173 = len(value_171.cells)
                                                                                        value_171.capacity = value_172 if value_173 <= value_172 else max(value_173, max(1, value_172 * 2))
                                                                                        if value_171.capacity != value_172:
                                                                                            value_171.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_174 = local_t2p_l42_cf6373f4d7_127
                                                                                    value_175 = value_174 == 117.0
                                                                                    if value_175:
                                                                                        def value_176():
                                                                                            nonlocal local_t2p_l41_2e65edf862_46, local_t2p_l42_cf6373f4d7_127
                                                                                            try:
                                                                                                local_t2p_l43_afdf41e8b9_176 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                try:
                                                                                                    local_t2p_l44_98e87f3811_177 = 1.0
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    while True:
                                                                                                        try:
                                                                                                            value_179 = local_t2p_l44_98e87f3811_177
                                                                                                            value_180 = value_179 <= 4.0
                                                                                                            value_181 = value_180
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        if not value_181:
                                                                                                            break
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_182 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                _stmt_stack[-1].append(value_182)
                                                                                                                if value_182 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_183 = value_182.get()
                                                                                                                _stmt_stack[-1].append(value_183)
                                                                                                                value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                                                                                                                value_185 = local_t2p_l44_98e87f3811_177
                                                                                                                value_186 = value_184 + value_185
                                                                                                                value_187 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                _stmt_stack[-1].append(value_187)
                                                                                                                if value_187 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_188 = value_187.get()
                                                                                                                _stmt_stack[-1].append(value_188)
                                                                                                                value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
                                                                                                                _stmt_stack[-1].append(value_189)
                                                                                                                if value_189 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_190 = value_189.get()
                                                                                                                _stmt_stack[-1].append(value_190)
                                                                                                                value_191 = len(value_190.cells)
                                                                                                                value_192 = int(value_191) & ((1 << 64) - 1)
                                                                                                                value_193 = float(value_192)
                                                                                                                value_194 = value_186 < value_193
                                                                                                                if value_194:
                                                                                                                    value_196 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                    _stmt_stack[-1].append(value_196)
                                                                                                                    if value_196 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_197 = value_196.get()
                                                                                                                    _stmt_stack[-1].append(value_197)
                                                                                                                    value_198 = (value_197._fields[0].get() if value_197._addressed & (1 << 0) else value_197._fields[0])
                                                                                                                    _stmt_stack[-1].append(value_198)
                                                                                                                    if value_198 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_199 = value_198.get()
                                                                                                                    _stmt_stack[-1].append(value_199)
                                                                                                                    value_200 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                    _stmt_stack[-1].append(value_200)
                                                                                                                    if value_200 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_201 = value_200.get()
                                                                                                                    _stmt_stack[-1].append(value_201)
                                                                                                                    value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                                                                                                                    value_203 = local_t2p_l44_98e87f3811_177
                                                                                                                    value_204 = value_202 + value_203
                                                                                                                    value_205 = value_204
                                                                                                                    if math.isnan(value_205):
                                                                                                                        value_205 = 0
                                                                                                                    elif math.isinf(value_205):
                                                                                                                        value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_205 = int(value_205)
                                                                                                                    value_206 = int(value_205) & ((1 << 64) - 1)
                                                                                                                    if value_206 < 0 or value_206 >= len(value_199.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_207 = value_199.cells[value_206].get()
                                                                                                                    value_208 = _Cell(value_207)
                                                                                                                    _stmt_stack[-1].append(value_208)
                                                                                                                    value_209 = fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83(state, value_208)
                                                                                                                    value_195 = value_209
                                                                                                                else:
                                                                                                                    value_210 = -(1.0)
                                                                                                                    value_195 = value_210
                                                                                                                local_t2p_l45_43479e4ff3_210 = value_195
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_212 = local_t2p_l45_43479e4ff3_210
                                                                                                                value_213 = value_212 < 0.0
                                                                                                                if value_213:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_214 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                        _stmt_stack[-1].append(value_214)
                                                                                                                        value_215 = _Cell(value_214)
                                                                                                                        _stmt_stack[-1].append(value_215)
                                                                                                                        value_216 = _Cell("Bad Unicode escape")
                                                                                                                        _stmt_stack[-1].append(value_216)
                                                                                                                        value_217 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                                        _stmt_stack[-1].append(value_217)
                                                                                                                        if value_217 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_218 = value_217.get()
                                                                                                                        _stmt_stack[-1].append(value_218)
                                                                                                                        value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                                                                                                                        value_220 = local_t2p_l44_98e87f3811_177
                                                                                                                        value_221 = value_219 + value_220
                                                                                                                        value_222 = _Cell(value_221)
                                                                                                                        _stmt_stack[-1].append(value_222)
                                                                                                                        value_223 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_215, value_216, value_222)
                                                                                                                        _stmt_stack[-1].append(value_223)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                        _stmt_stack[-1].append(value_224)
                                                                                                                        raise _Return(value_224)
                                                                                                                else:
                                                                                                                    pass
                                                                                                            try:
                                                                                                                value_225 = local_t2p_l43_afdf41e8b9_176
                                                                                                                value_226 = value_225 * 16.0
                                                                                                                value_227 = local_t2p_l45_43479e4ff3_210
                                                                                                                value_228 = value_226 + value_227
                                                                                                                local_t2p_l43_afdf41e8b9_176 = value_228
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
                                                                                                                value_229 = local_t2p_l44_98e87f3811_177
                                                                                                                value_230 = value_229 + 1.0
                                                                                                                local_t2p_l44_98e87f3811_177 = value_230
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
                                                                                                value_231 = local_t2p_l40_8779ef86a9_14.get()
                                                                                                _stmt_stack[-1].append(value_231)
                                                                                                if value_231 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_232 = value_231.get()
                                                                                                _stmt_stack[-1].append(value_232)
                                                                                                value_233 = local_t2p_l43_afdf41e8b9_176
                                                                                                value_234 = value_232.capacity
                                                                                                try:
                                                                                                    value_232.cells.append(_Cell(value_233))
                                                                                                    value_235 = len(value_232.cells)
                                                                                                    value_232.capacity = value_234 if value_235 <= value_234 else max(value_235, max(1, value_234 * 2))
                                                                                                    if value_232.capacity != value_234:
                                                                                                        value_232.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                            try:
                                                                                                value_236 = None
                                                                                                try:
                                                                                                    value_238 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                    if value_238 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_239 = value_238.get()
                                                                                                    value_237 = value_239
                                                                                                except PortableFault as value_240:
                                                                                                    value_236 = value_240
                                                                                                    value_237 = None
                                                                                                value_241 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                if value_241 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_242 = value_241.get()
                                                                                                value_243 = (value_242._fields[1].get() if value_242._addressed & (1 << 1) else value_242._fields[1])
                                                                                                value_244 = value_243 + 4.0
                                                                                                if value_236 is not None:
                                                                                                    raise value_236
                                                                                                value_237._cell(1).value = value_244
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_176()
                                                                                    else:
                                                                                        def value_245():
                                                                                            nonlocal local_t2p_l41_2e65edf862_46, local_t2p_l42_cf6373f4d7_127
                                                                                            with _roots.heap.statement_context:
                                                                                                value_246 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                _stmt_stack[-1].append(value_246)
                                                                                                value_247 = _Cell(value_246)
                                                                                                _stmt_stack[-1].append(value_247)
                                                                                                value_248 = _Cell("Bad escaped character")
                                                                                                _stmt_stack[-1].append(value_248)
                                                                                                value_249 = local_t2p_l38_1ba6fabe56_0.get()
                                                                                                _stmt_stack[-1].append(value_249)
                                                                                                if value_249 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_250 = value_249.get()
                                                                                                _stmt_stack[-1].append(value_250)
                                                                                                value_251 = (value_250._fields[1].get() if value_250._addressed & (1 << 1) else value_250._fields[1])
                                                                                                value_252 = _Cell(value_251)
                                                                                                _stmt_stack[-1].append(value_252)
                                                                                                value_253 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_247, value_248, value_252)
                                                                                                _stmt_stack[-1].append(value_253)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_254)
                                                                                                raise _Return(value_254)
                                                                                        value_245()
                                            value_149()
                            try:
                                value_255 = None
                                try:
                                    value_257 = local_t2p_l38_1ba6fabe56_0.get()
                                    if value_257 is None:
                                        raise PortableFault(1, None)
                                    value_258 = value_257.get()
                                    value_256 = value_258
                                except PortableFault as value_259:
                                    value_255 = value_259
                                    value_256 = None
                                value_260 = local_t2p_l38_1ba6fabe56_0.get()
                                if value_260 is None:
                                    raise PortableFault(1, None)
                                value_261 = value_260.get()
                                value_262 = (value_261._fields[1].get() if value_261._addressed & (1 << 1) else value_261._fields[1])
                                value_263 = value_262 + 1.0
                                if value_255 is not None:
                                    raise value_255
                                value_256._cell(1).value = value_263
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

_linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b = False
def fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, local_t2p_l46_1d7e83e9bb_0):
    "Generated function: fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b"
    global _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = local_t2p_l46_1d7e83e9bb_0.get()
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
                        value_17 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_16)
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
                value_18 = local_t2p_l46_1d7e83e9bb_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = local_t2p_l46_1d7e83e9bb_0.get()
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
                local_t2p_l47_e24738c294_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l47_e24738c294_27
                value_30 = value_29 == 34.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, value_32)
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
                value_34 = local_t2p_l47_e24738c294_27
                value_35 = value_34 == 45.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l47_e24738c294_27
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_38)
                    value_36 = value_39
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2(state, value_41)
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
                value_43 = local_t2p_l47_e24738c294_27
                value_44 = value_43 == 123.0
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3(state, value_46)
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
                value_48 = local_t2p_l47_e24738c294_27
                value_49 = value_48 == 91.0
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        _roots.operands[0].append(value_52)
                        return value_52
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l47_e24738c294_27
                value_54 = value_53 == 116.0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("true")
                        _stmt_stack[-1].append(value_57)
                        value_58 = True
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_56, value_57, value_60)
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
                value_62 = local_t2p_l47_e24738c294_27
                value_63 = value_62 == 102.0
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("false")
                        _stmt_stack[-1].append(value_66)
                        value_67 = False
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_65, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l47_e24738c294_27
                value_72 = value_71 == 110.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("null")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_74, value_75, value_77)
                        _stmt_stack[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("")
                _stmt_stack[-1].append(value_85)
                value_86 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_80, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3 = False
def fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3(state, local_t2p_l48_6e13c3f6c3_0):
    "Generated function: fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3"
    global _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3 = True
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l48_6e13c3f6c3_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l48_6e13c3f6c3_0.get()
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
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_11)
                local_t2p_l49_dfa465f779_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(125.0)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_17, value_18)
                if value_19:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l48_6e13c3f6c3_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        value_25 = local_t2p_l48_6e13c3f6c3_0.get()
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
                        value_29 = local_t2p_l49_dfa465f779_11.get()
                        _roots.operands[0].append(value_29)
                        return value_29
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
                local_t2p_l50_a93244f920_29 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(34.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_36, value_37)
                                    value_39 = not (value_38)
                                    if value_39:
                                        def value_40():
                                            nonlocal local_t2p_l50_a93244f920_29
                                            _stmt_stack.append([])
                                            try:
                                                value_41 = local_t2p_l48_6e13c3f6c3_0.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = local_t2p_l48_6e13c3f6c3_0.get()
                                                _stmt_stack[-1].append(value_43)
                                                if value_43 is None:
                                                    raise PortableFault(1, None)
                                                value_44 = value_43.get()
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = local_t2p_l50_a93244f920_29
                                                if value_47:
                                                    value_48 = "Expected property name or '}'"
                                                else:
                                                    value_48 = "Expected double-quoted property name"
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_42, value_46, value_49)
                                                _stmt_stack[-1].append(value_50)
                                                _roots.operands[0].append(value_50)
                                                return (value_50,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_40()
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
                                    local_t2p_l50_a93244f920_29 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_54)
                                    local_t2p_l51_495981ac44_55 = value_55
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(58.0)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_61, value_62)
                                    value_64 = not (value_63)
                                    if value_64:
                                        def value_65():
                                            nonlocal local_t2p_l50_a93244f920_29, local_t2p_l51_495981ac44_55
                                            _stmt_stack.append([])
                                            try:
                                                value_66 = local_t2p_l48_6e13c3f6c3_0.get()
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = local_t2p_l48_6e13c3f6c3_0.get()
                                                _stmt_stack[-1].append(value_68)
                                                if value_68 is None:
                                                    raise PortableFault(1, None)
                                                value_69 = value_68.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("Expected ':' after property name")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_67, value_71, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                _roots.operands[0].append(value_73)
                                                return (value_73,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_65()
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
                                    value_74 = None
                                    try:
                                        value_76 = local_t2p_l48_6e13c3f6c3_0.get()
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        value_75 = value_77
                                    except PortableFault as value_78:
                                        value_74 = value_78
                                        value_75 = None
                                    value_79 = local_t2p_l48_6e13c3f6c3_0.get()
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                    value_82 = value_81 + 1.0
                                    if value_74 is not None:
                                        raise value_74
                                    value_75._cell(1).value = value_82
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l52_4223434bf1_85 = _roots.bind(_Cell(value_85))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l49_dfa465f779_11.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = value_87.tag
                                    value_89 = value_88 == 7
                                    if value_89:
                                        def value_90():
                                            nonlocal local_t2p_l50_a93244f920_29, local_t2p_l51_495981ac44_55
                                            _stmt_stack.append([])
                                            try:
                                                value_91 = local_t2p_l49_dfa465f779_11.get()
                                                _stmt_stack[-1].append(value_91)
                                                if value_91.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_92 = value_91._read(0)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = local_t2p_l51_495981ac44_55
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = local_t2p_l52_4223434bf1_85.get()
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(True)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(True)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(True)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_93, value_95, value_97, value_98, value_99, value_100)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_90()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_103)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_105 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(44.0)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_106, value_107)
                                    if value_108:
                                        def value_109():
                                            nonlocal local_t2p_l50_a93244f920_29, local_t2p_l51_495981ac44_55
                                            try:
                                                value_110 = None
                                                try:
                                                    value_112 = local_t2p_l48_6e13c3f6c3_0.get()
                                                    if value_112 is None:
                                                        raise PortableFault(1, None)
                                                    value_113 = value_112.get()
                                                    value_111 = value_113
                                                except PortableFault as value_114:
                                                    value_110 = value_114
                                                    value_111 = None
                                                value_115 = local_t2p_l48_6e13c3f6c3_0.get()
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
                                    value_119 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(125.0)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_120, value_121)
                                    if value_122:
                                        def value_123():
                                            nonlocal local_t2p_l50_a93244f920_29, local_t2p_l51_495981ac44_55
                                            try:
                                                value_124 = None
                                                try:
                                                    value_126 = local_t2p_l48_6e13c3f6c3_0.get()
                                                    if value_126 is None:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_126.get()
                                                    value_125 = value_127
                                                except PortableFault as value_128:
                                                    value_124 = value_128
                                                    value_125 = None
                                                value_129 = local_t2p_l48_6e13c3f6c3_0.get()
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
                                                value_133 = local_t2p_l49_dfa465f779_11.get()
                                                _stmt_stack[-1].append(value_133)
                                                _roots.operands[0].append(value_133)
                                                return (value_133,)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_134 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l48_6e13c3f6c3_0.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = (value_137._fields[1].get() if value_137._addressed & (1 << 1) else value_137._fields[1])
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("Expected ',' or '}' after property value")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_135, value_139, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    _roots.operands[0].append(value_141)
                                    return value_141
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3 = False
def fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3(state, local_t2p_l53_5fc9cb59f5_0):
    "Generated function: fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3"
    global _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3, unit_73e301235121
    if not _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l53_5fc9cb59f5_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l53_5fc9cb59f5_0.get()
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
                        local_t2p_l54_0591951947_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l54_0591951947_11)
                    value_14 = value_13
                local_t2p_l55_88de113ff7_14 = value_14
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(93.0)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_20, value_21)
                if value_22:
                    try:
                        value_23 = None
                        try:
                            value_25 = local_t2p_l53_5fc9cb59f5_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_24 = value_26
                        except PortableFault as value_27:
                            value_23 = value_27
                            value_24 = None
                        value_28 = local_t2p_l53_5fc9cb59f5_0.get()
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
                        value_32 = local_t2p_l55_88de113ff7_14
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_33)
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
                                value_36 = local_t2p_l55_88de113ff7_14
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_39)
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
                                value_43 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(44.0)
                                _stmt_stack[-1].append(value_48)
                                value_49 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_47, value_48)
                                if value_49:
                                    try:
                                        value_50 = None
                                        try:
                                            value_52 = local_t2p_l53_5fc9cb59f5_0.get()
                                            if value_52 is None:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.get()
                                            value_51 = value_53
                                        except PortableFault as value_54:
                                            value_50 = value_54
                                            value_51 = None
                                        value_55 = local_t2p_l53_5fc9cb59f5_0.get()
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
                                value_59 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(93.0)
                                _stmt_stack[-1].append(value_61)
                                value_62 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_60, value_61)
                                if value_62:
                                    try:
                                        value_63 = None
                                        try:
                                            value_65 = local_t2p_l53_5fc9cb59f5_0.get()
                                            if value_65 is None:
                                                raise PortableFault(1, None)
                                            value_66 = value_65.get()
                                            value_64 = value_66
                                        except PortableFault as value_67:
                                            value_63 = value_67
                                            value_64 = None
                                        value_68 = local_t2p_l53_5fc9cb59f5_0.get()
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
                                        value_72 = local_t2p_l55_88de113ff7_14
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_73)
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
                                value_75 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l53_5fc9cb59f5_0.get()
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
                                value_82 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_76, value_80, value_81)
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

_linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706 = False
def fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2):
    "Generated function: fn_t2p_rt_json_ts_internalize_8894____10e2410706"
    global _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l57_b6d032597d_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l59_1390630493_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l59_1390630493_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 == 7
                if value_12:
                    with _roots.heap.scope_context:
                        try:
                            value_13 = local_t2p_l59_1390630493_8.get()
                            if value_13.tag != 7:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                            value_17 = _storage._copy_1ace6f09ebc9cd(value_16, False)
                            local_t2p_l60_9f8a8b22eb_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l60_9f8a8b22eb_17
                            value_20 = _storage._read_tag_1ace6f09ebc9cd(value_19, _roots.operands[-1])
                            value_21 = value_20 == 3
                            if value_21:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l59_1390630493_8.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_23)
                                    local_t2p_l61_2f58a2b6a6_24 = value_24
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l62_b3013a9588_25 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_27 = local_t2p_l62_b3013a9588_25
                                                value_28 = local_t2p_l61_2f58a2b6a6_24
                                                value_29 = value_27 < value_28
                                                value_30 = value_29
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_30:
                                                break
                                            try:
                                                def value_31():
                                                    nonlocal local_t2p_l61_2f58a2b6a6_24, local_t2p_l62_b3013a9588_25
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l59_1390630493_8.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_34 = local_t2p_l62_b3013a9588_25
                                                                local_t2p_l63_db453540ac_34 = value_34
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_36 = local_t2p_l63_db453540ac_34
                                                            value_37 = value_36 == 0.0
                                                            if value_37:
                                                                value_38 = "0"
                                                            else:
                                                                value_39 = local_t2p_l63_db453540ac_34
                                                                value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                                                value_38 = value_40
                                                            value_41 = _roots.keep(value_38)
                                                        value_42 = value_41 + ""
                                                        value_43 = "" + value_42
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = local_t2p_l58_6c79e4146d_2.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = _Cell(value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = fn_t2p_rt_json_ts_revive_9411____704c945da0(state, value_33, value_44, value_46)
                                                value_31()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_48():
                                                    nonlocal local_t2p_l61_2f58a2b6a6_24, local_t2p_l62_b3013a9588_25
                                                    try:
                                                        value_49 = local_t2p_l62_b3013a9588_25
                                                        value_50 = value_49 + 1.0
                                                        local_t2p_l62_b3013a9588_25 = value_50
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_48()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l59_1390630493_8.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        local_t2p_l64_adcd6ff785_53 = _roots.bind(_Cell(value_53))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_55():
                                            try:
                                                local_t2p_l65_f9c133897b_55 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_57 = local_t2p_l65_f9c133897b_55
                                                        value_58 = local_t2p_l64_adcd6ff785_53.get()
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        value_60 = len(value_59.cells)
                                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                                        value_62 = float(value_61)
                                                        value_63 = value_57 < value_62
                                                        value_64 = value_63
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_64:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l59_1390630493_8.get()
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = local_t2p_l64_adcd6ff785_53.get()
                                                            _stmt_stack[-1].append(value_67)
                                                            if value_67 is None:
                                                                raise PortableFault(1, None)
                                                            value_68 = value_67.get()
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = local_t2p_l65_f9c133897b_55
                                                            value_70 = value_69
                                                            if math.isnan(value_70):
                                                                value_70 = 0
                                                            elif math.isinf(value_70):
                                                                value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                                            else:
                                                                value_70 = int(value_70)
                                                            value_71 = int(value_70) & ((1 << 64) - 1)
                                                            if value_71 < 0 or value_71 >= len(value_68.cells):
                                                                raise PortableFault(1, None)
                                                            value_72 = value_68.cells[value_71].get()
                                                            value_73 = _Cell(value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l58_6c79e4146d_2.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = _Cell(value_74)
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = fn_t2p_rt_json_ts_revive_9411____704c945da0(state, value_66, value_73, value_75)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_77 = local_t2p_l65_f9c133897b_55
                                                            value_78 = value_77 + 1.0
                                                            local_t2p_l65_f9c133897b_55 = value_78
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_55()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l58_6c79e4146d_2.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    try:
                        value_83 = local_t2p_l57_b6d032597d_1.get()
                        value_84 = value_83
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l59_1390630493_8.get()
                        value_88 = _Cell(value_87)
                        value_89 = _Vector([value_86, value_88], 2)
                        local_t2p_l66_5e235f308e_89 = _roots.bind(_Cell(value_89))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l66_5e235f308e_89)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_80, value_82, value_93)
                _stmt_stack[-1].append(value_94)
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

_linked_fn_t2p_rt_json_ts_revive_9411____704c945da0 = False
def fn_t2p_rt_json_ts_revive_9411____704c945da0(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2) -> None:
    "Generated function: fn_t2p_rt_json_ts_revive_9411____704c945da0"
    global _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0 = True
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l68_7c1e8a52bd_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69_b7c6e616fa_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, value_5, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l70_df915044d4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l70_df915044d4_10
                value_13 = value_12.tag
                value_14 = value_13 == 0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l67_c324e1f797_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l68_7c1e8a52bd_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6(state, value_16, value_18, value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l67_c324e1f797_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l68_7c1e8a52bd_1.get()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l70_df915044d4_10
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_22, value_24, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf = False
def fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1):
    "Generated function: fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf"
    global _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf, unit_3d0c4d3b503e, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf = True
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1,)) as _roots:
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
                                value_3 = local_t2p_l71_410ee583b3_0.get()
                                value_4 = value_3.encode('utf-16-le')
                                def value_5(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_6 = value_5(value_4)
                                local_t2p_l73_0c46b7f83c_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l73_0c46b7f83c_6)
                            value_9 = value_8
                        value_10 = local_t2p_l71_410ee583b3_0.get()
                        value_11 = _roots.keep(Type_t2p_rt_json_ts_JsonState_1028____e1581794af(value_9, 0.0, value_10))
                        local_t2p_l74_dfd2936577_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l74_dfd2936577_11)
                    value_14 = value_13
                local_t2p_l75_8904cfc5f1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l75_8904cfc5f1_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l76_7abea40ec6_18 = value_18
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l75_8904cfc5f1_14
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l75_8904cfc5f1_14
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = local_t2p_l75_8904cfc5f1_14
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
                        value_34 = local_t2p_l75_8904cfc5f1_14
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l75_8904cfc5f1_14
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("after JSON")
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_35, value_39, value_40)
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
                value_42 = local_t2p_l72_8a8b358134_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_43)
                value_45 = not (value_44)
                if value_45:
                    try:
                        value_46 = local_t2p_l76_7abea40ec6_18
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
                value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_47)
                local_t2p_l77_93acd82ba8_47 = value_47
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l77_93acd82ba8_47
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("")
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l76_7abea40ec6_18
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_50, value_51, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l77_93acd82ba8_47
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("")
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l72_8a8b358134_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, value_56, value_57, value_59)
                _stmt_stack[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031 = False
def fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1):
    "Generated function: fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031"
    global _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l79_e582939d8a_1.get()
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
                    value_10 = local_t2p_l79_e582939d8a_1.get()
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
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_15)
                    value_9 = value_16
                else:
                    value_9 = "undefined"
                local_t2p_l80_57d75c6e32_16 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l80_57d75c6e32_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l79_e582939d8a_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 > 1.0
                if value_25:
                    value_27 = local_t2p_l79_e582939d8a_1.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = 1.0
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
                    _stmt_stack[-1].append(value_31)
                    value_26 = value_31
                else:
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_32)
                    value_26 = value_32
                value_33 = _Cell(value_26)
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, value_19, value_33)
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

def fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_write_10474____4f12da48e7"
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l82_620cd159b2_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l83_8862fa430a_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l83_8862fa430a_6)
                    value_9 = value_8
                local_t2p_l84_b80febd6a6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l85_d19e62c43f_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l85_d19e62c43f_10
                            value_13 = local_t2p_l84_b80febd6a6_9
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
                                value_20 = local_t2p_l81_ac80d6242e_0.get()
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
                                value_24 = local_t2p_l84_b80febd6a6_9
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l85_d19e62c43f_10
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
                                value_32 = local_t2p_l85_d19e62c43f_10
                                value_33 = value_32 + 1.0
                                local_t2p_l85_d19e62c43f_10 = value_33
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

def fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_quote_10653____5488c711e7"
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l86_e42fdd540d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l87_b8501ed3b0_1.get()
                        value_6 = value_5.encode('utf-16-le')
                        def value_7(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_8 = value_7(value_6)
                        local_t2p_l88_53a4f681e3_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l88_53a4f681e3_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c"
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l91_73f9084c56_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l91_73f9084c56_6)
                    value_9 = value_8
                local_t2p_l92_887e886a3b_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.capacity
                try:
                    value_14.cells.append(_Cell(34.0))
                    value_16 = len(value_14.cells)
                    value_14.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                    if value_14.capacity != value_15:
                        value_14.owner = object()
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
                    local_t2p_l93_bae8f70828_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = local_t2p_l93_bae8f70828_16
                            value_19 = local_t2p_l90_7eadb0def4_1.get()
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
                            try:
                                value_26 = local_t2p_l90_7eadb0def4_1.get()
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = local_t2p_l93_bae8f70828_16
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
                                local_t2p_l94_457d2acd90_31 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l94_457d2acd90_31
                                value_34 = value_33 == 34.0
                                value_35 = value_34
                                if not value_34:
                                    value_36 = local_t2p_l94_457d2acd90_31
                                    value_37 = value_36 == 92.0
                                    value_35 = value_37
                                if value_35:
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = local_t2p_l89_8ab40717a2_0.get()
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                        _stmt_stack[-1].append(value_40)
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = value_41.capacity
                                        try:
                                            value_41.cells.append(_Cell(92.0))
                                            value_43 = len(value_41.cells)
                                            value_41.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                            if value_41.capacity != value_42:
                                                value_41.owner = object()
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
                                        value_44 = local_t2p_l89_8ab40717a2_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l94_457d2acd90_31
                                        value_49 = value_47.capacity
                                        try:
                                            value_47.cells.append(_Cell(value_48))
                                            value_50 = len(value_47.cells)
                                            value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                            if value_47.capacity != value_49:
                                                value_47.owner = object()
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
                                        value_51 = local_t2p_l94_457d2acd90_31
                                        value_52 = value_51 == 8.0
                                        if value_52:
                                            def value_53():
                                                nonlocal local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                                _stmt_stack.append([])
                                                try:
                                                    value_54 = local_t2p_l89_8ab40717a2_0.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell("\\b")
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_55, value_56)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_53()
                                        else:
                                            def value_58():
                                                nonlocal local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                                with _roots.heap.statement_context:
                                                    value_59 = local_t2p_l94_457d2acd90_31
                                                    value_60 = value_59 == 9.0
                                                    if value_60:
                                                        with _roots.heap.statement_context:
                                                            value_61 = local_t2p_l89_8ab40717a2_0.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = _Cell("\\t")
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_62, value_63)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l94_457d2acd90_31
                                                            value_66 = value_65 == 10.0
                                                            if value_66:
                                                                with _roots.heap.statement_context:
                                                                    value_67 = local_t2p_l89_8ab40717a2_0.get()
                                                                    _stmt_stack[-1].append(value_67)
                                                                    value_68 = _Cell(value_67)
                                                                    _stmt_stack[-1].append(value_68)
                                                                    value_69 = _Cell("\\n")
                                                                    _stmt_stack[-1].append(value_69)
                                                                    value_70 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_68, value_69)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_71 = local_t2p_l94_457d2acd90_31
                                                                    value_72 = value_71 == 12.0
                                                                    if value_72:
                                                                        with _roots.heap.statement_context:
                                                                            value_73 = local_t2p_l89_8ab40717a2_0.get()
                                                                            _stmt_stack[-1].append(value_73)
                                                                            value_74 = _Cell(value_73)
                                                                            _stmt_stack[-1].append(value_74)
                                                                            value_75 = _Cell("\\f")
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_74, value_75)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_77 = local_t2p_l94_457d2acd90_31
                                                                            value_78 = value_77 == 13.0
                                                                            if value_78:
                                                                                with _roots.heap.statement_context:
                                                                                    value_79 = local_t2p_l89_8ab40717a2_0.get()
                                                                                    _stmt_stack[-1].append(value_79)
                                                                                    value_80 = _Cell(value_79)
                                                                                    _stmt_stack[-1].append(value_80)
                                                                                    value_81 = _Cell("\\r")
                                                                                    _stmt_stack[-1].append(value_81)
                                                                                    value_82 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_80, value_81)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_83 = local_t2p_l94_457d2acd90_31
                                                                                    value_84 = value_83 >= 55296.0
                                                                                    value_85 = value_84
                                                                                    if value_84:
                                                                                        value_86 = local_t2p_l94_457d2acd90_31
                                                                                        value_87 = value_86 <= 57343.0
                                                                                        value_85 = value_87
                                                                                    if value_85:
                                                                                        def value_88():
                                                                                            nonlocal local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                                                                            with _roots.heap.statement_context:
                                                                                                value_89 = local_t2p_l94_457d2acd90_31
                                                                                                value_90 = value_89 <= 56319.0
                                                                                                value_91 = value_90
                                                                                                if value_90:
                                                                                                    value_92 = local_t2p_l93_bae8f70828_16
                                                                                                    value_93 = value_92 + 1.0
                                                                                                    value_94 = local_t2p_l90_7eadb0def4_1.get()
                                                                                                    _stmt_stack[-1].append(value_94)
                                                                                                    if value_94 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_95 = value_94.get()
                                                                                                    _stmt_stack[-1].append(value_95)
                                                                                                    value_96 = len(value_95.cells)
                                                                                                    value_97 = int(value_96) & ((1 << 64) - 1)
                                                                                                    value_98 = float(value_97)
                                                                                                    value_99 = value_93 < value_98
                                                                                                    value_91 = value_99
                                                                                                value_100 = value_91
                                                                                                if value_91:
                                                                                                    value_101 = local_t2p_l90_7eadb0def4_1.get()
                                                                                                    _stmt_stack[-1].append(value_101)
                                                                                                    if value_101 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_102 = value_101.get()
                                                                                                    _stmt_stack[-1].append(value_102)
                                                                                                    value_103 = local_t2p_l93_bae8f70828_16
                                                                                                    value_104 = value_103 + 1.0
                                                                                                    value_105 = value_104
                                                                                                    if math.isnan(value_105):
                                                                                                        value_105 = 0
                                                                                                    elif math.isinf(value_105):
                                                                                                        value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                                                                    else:
                                                                                                        value_105 = int(value_105)
                                                                                                    value_106 = int(value_105) & ((1 << 64) - 1)
                                                                                                    if value_106 < 0 or value_106 >= len(value_102.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_107 = value_102.cells[value_106].get()
                                                                                                    value_108 = value_107 >= 56320.0
                                                                                                    value_100 = value_108
                                                                                                value_109 = value_100
                                                                                                if value_100:
                                                                                                    value_110 = local_t2p_l90_7eadb0def4_1.get()
                                                                                                    _stmt_stack[-1].append(value_110)
                                                                                                    if value_110 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_111 = value_110.get()
                                                                                                    _stmt_stack[-1].append(value_111)
                                                                                                    value_112 = local_t2p_l93_bae8f70828_16
                                                                                                    value_113 = value_112 + 1.0
                                                                                                    value_114 = value_113
                                                                                                    if math.isnan(value_114):
                                                                                                        value_114 = 0
                                                                                                    elif math.isinf(value_114):
                                                                                                        value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                                                                                                    else:
                                                                                                        value_114 = int(value_114)
                                                                                                    value_115 = int(value_114) & ((1 << 64) - 1)
                                                                                                    if value_115 < 0 or value_115 >= len(value_111.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_116 = value_111.cells[value_115].get()
                                                                                                    value_117 = value_116 <= 57343.0
                                                                                                    value_109 = value_117
                                                                                                if value_109:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_118 = local_t2p_l89_8ab40717a2_0.get()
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
                                                                                                        value_122 = local_t2p_l94_457d2acd90_31
                                                                                                        value_123 = value_121.capacity
                                                                                                        try:
                                                                                                            value_121.cells.append(_Cell(value_122))
                                                                                                            value_124 = len(value_121.cells)
                                                                                                            value_121.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                                                                                                            if value_121.capacity != value_123:
                                                                                                                value_121.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                    try:
                                                                                                        value_125 = local_t2p_l93_bae8f70828_16
                                                                                                        value_126 = value_125 + 1.0
                                                                                                        local_t2p_l93_bae8f70828_16 = value_126
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_127 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_127)
                                                                                                        if value_127 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_128 = value_127.get()
                                                                                                        _stmt_stack[-1].append(value_128)
                                                                                                        value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                                                                                                        _stmt_stack[-1].append(value_129)
                                                                                                        if value_129 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_130 = value_129.get()
                                                                                                        _stmt_stack[-1].append(value_130)
                                                                                                        value_131 = local_t2p_l90_7eadb0def4_1.get()
                                                                                                        _stmt_stack[-1].append(value_131)
                                                                                                        if value_131 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_132 = value_131.get()
                                                                                                        _stmt_stack[-1].append(value_132)
                                                                                                        value_133 = local_t2p_l93_bae8f70828_16
                                                                                                        value_134 = value_133
                                                                                                        if math.isnan(value_134):
                                                                                                            value_134 = 0
                                                                                                        elif math.isinf(value_134):
                                                                                                            value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                                                                        else:
                                                                                                            value_134 = int(value_134)
                                                                                                        value_135 = int(value_134) & ((1 << 64) - 1)
                                                                                                        if value_135 < 0 or value_135 >= len(value_132.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_136 = value_132.cells[value_135].get()
                                                                                                        value_137 = value_130.capacity
                                                                                                        try:
                                                                                                            value_130.cells.append(_Cell(value_136))
                                                                                                            value_138 = len(value_130.cells)
                                                                                                            value_130.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                                                                                            if value_130.capacity != value_137:
                                                                                                                value_130.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_139 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_139)
                                                                                                        value_140 = _Cell(value_139)
                                                                                                        _stmt_stack[-1].append(value_140)
                                                                                                        value_141 = _Cell("\\ud")
                                                                                                        _stmt_stack[-1].append(value_141)
                                                                                                        value_142 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_140, value_141)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_143 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_143)
                                                                                                        if value_143 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_144 = value_143.get()
                                                                                                        _stmt_stack[-1].append(value_144)
                                                                                                        value_145 = (value_144._fields[0].get() if value_144._addressed & (1 << 0) else value_144._fields[0])
                                                                                                        _stmt_stack[-1].append(value_145)
                                                                                                        if value_145 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_146 = value_145.get()
                                                                                                        _stmt_stack[-1].append(value_146)
                                                                                                        value_147 = local_t2p_l92_887e886a3b_9.get()
                                                                                                        _stmt_stack[-1].append(value_147)
                                                                                                        if value_147 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_148 = value_147.get()
                                                                                                        _stmt_stack[-1].append(value_148)
                                                                                                        value_149 = local_t2p_l94_457d2acd90_31
                                                                                                        if 4096.0 == 0.0:
                                                                                                            value_150 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_150 = math.fmod(value_149, 4096.0)
                                                                                                            except ValueError:
                                                                                                                value_150 = float('nan')
                                                                                                        value_151 = local_t2p_l94_457d2acd90_31
                                                                                                        if 256.0 == 0.0:
                                                                                                            value_152 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_152 = math.fmod(value_151, 256.0)
                                                                                                            except ValueError:
                                                                                                                value_152 = float('nan')
                                                                                                        value_153 = value_150 - value_152
                                                                                                        if 256.0 == 0.0:
                                                                                                            value_154 = float('nan') if value_153 == 0.0 or math.isnan(value_153) else math.copysign(float('inf'), value_153 * math.copysign(1.0, 256.0))
                                                                                                        else:
                                                                                                            value_154 = value_153 / 256.0
                                                                                                        value_155 = value_154
                                                                                                        if math.isnan(value_155):
                                                                                                            value_155 = 0
                                                                                                        elif math.isinf(value_155):
                                                                                                            value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                                                                                        else:
                                                                                                            value_155 = int(value_155)
                                                                                                        value_156 = int(value_155) & ((1 << 64) - 1)
                                                                                                        if value_156 < 0 or value_156 >= len(value_148.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_157 = value_148.cells[value_156].get()
                                                                                                        value_158 = value_146.capacity
                                                                                                        try:
                                                                                                            value_146.cells.append(_Cell(value_157))
                                                                                                            value_159 = len(value_146.cells)
                                                                                                            value_146.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                                                                                            if value_146.capacity != value_158:
                                                                                                                value_146.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_160 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_160)
                                                                                                        if value_160 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_161 = value_160.get()
                                                                                                        _stmt_stack[-1].append(value_161)
                                                                                                        value_162 = (value_161._fields[0].get() if value_161._addressed & (1 << 0) else value_161._fields[0])
                                                                                                        _stmt_stack[-1].append(value_162)
                                                                                                        if value_162 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_163 = value_162.get()
                                                                                                        _stmt_stack[-1].append(value_163)
                                                                                                        value_164 = local_t2p_l92_887e886a3b_9.get()
                                                                                                        _stmt_stack[-1].append(value_164)
                                                                                                        if value_164 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_165 = value_164.get()
                                                                                                        _stmt_stack[-1].append(value_165)
                                                                                                        value_166 = local_t2p_l94_457d2acd90_31
                                                                                                        if 256.0 == 0.0:
                                                                                                            value_167 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_167 = math.fmod(value_166, 256.0)
                                                                                                            except ValueError:
                                                                                                                value_167 = float('nan')
                                                                                                        value_168 = local_t2p_l94_457d2acd90_31
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_169 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_169 = math.fmod(value_168, 16.0)
                                                                                                            except ValueError:
                                                                                                                value_169 = float('nan')
                                                                                                        value_170 = value_167 - value_169
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_171 = float('nan') if value_170 == 0.0 or math.isnan(value_170) else math.copysign(float('inf'), value_170 * math.copysign(1.0, 16.0))
                                                                                                        else:
                                                                                                            value_171 = value_170 / 16.0
                                                                                                        value_172 = value_171
                                                                                                        if math.isnan(value_172):
                                                                                                            value_172 = 0
                                                                                                        elif math.isinf(value_172):
                                                                                                            value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                                                                                        else:
                                                                                                            value_172 = int(value_172)
                                                                                                        value_173 = int(value_172) & ((1 << 64) - 1)
                                                                                                        if value_173 < 0 or value_173 >= len(value_165.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_174 = value_165.cells[value_173].get()
                                                                                                        value_175 = value_163.capacity
                                                                                                        try:
                                                                                                            value_163.cells.append(_Cell(value_174))
                                                                                                            value_176 = len(value_163.cells)
                                                                                                            value_163.capacity = value_175 if value_176 <= value_175 else max(value_176, max(1, value_175 * 2))
                                                                                                            if value_163.capacity != value_175:
                                                                                                                value_163.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_177 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_177)
                                                                                                        if value_177 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_178 = value_177.get()
                                                                                                        _stmt_stack[-1].append(value_178)
                                                                                                        value_179 = (value_178._fields[0].get() if value_178._addressed & (1 << 0) else value_178._fields[0])
                                                                                                        _stmt_stack[-1].append(value_179)
                                                                                                        if value_179 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_180 = value_179.get()
                                                                                                        _stmt_stack[-1].append(value_180)
                                                                                                        value_181 = local_t2p_l92_887e886a3b_9.get()
                                                                                                        _stmt_stack[-1].append(value_181)
                                                                                                        if value_181 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_182 = value_181.get()
                                                                                                        _stmt_stack[-1].append(value_182)
                                                                                                        value_183 = local_t2p_l94_457d2acd90_31
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_184 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_184 = math.fmod(value_183, 16.0)
                                                                                                            except ValueError:
                                                                                                                value_184 = float('nan')
                                                                                                        value_185 = value_184
                                                                                                        if math.isnan(value_185):
                                                                                                            value_185 = 0
                                                                                                        elif math.isinf(value_185):
                                                                                                            value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                                                                                        else:
                                                                                                            value_185 = int(value_185)
                                                                                                        value_186 = int(value_185) & ((1 << 64) - 1)
                                                                                                        if value_186 < 0 or value_186 >= len(value_182.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_187 = value_182.cells[value_186].get()
                                                                                                        value_188 = value_180.capacity
                                                                                                        try:
                                                                                                            value_180.cells.append(_Cell(value_187))
                                                                                                            value_189 = len(value_180.cells)
                                                                                                            value_180.capacity = value_188 if value_189 <= value_188 else max(value_189, max(1, value_188 * 2))
                                                                                                            if value_180.capacity != value_188:
                                                                                                                value_180.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                        value_88()
                                                                                    else:
                                                                                        def value_190():
                                                                                            nonlocal local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                                                                            with _roots.heap.statement_context:
                                                                                                value_191 = local_t2p_l94_457d2acd90_31
                                                                                                value_192 = value_191 < 32.0
                                                                                                if value_192:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_193 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_193)
                                                                                                        value_194 = _Cell(value_193)
                                                                                                        _stmt_stack[-1].append(value_194)
                                                                                                        value_195 = _Cell("\\u00")
                                                                                                        _stmt_stack[-1].append(value_195)
                                                                                                        value_196 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_194, value_195)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_197 = local_t2p_l89_8ab40717a2_0.get()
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
                                                                                                        value_201 = local_t2p_l92_887e886a3b_9.get()
                                                                                                        _stmt_stack[-1].append(value_201)
                                                                                                        if value_201 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_202 = value_201.get()
                                                                                                        _stmt_stack[-1].append(value_202)
                                                                                                        value_203 = local_t2p_l94_457d2acd90_31
                                                                                                        value_204 = local_t2p_l94_457d2acd90_31
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_205 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_205 = math.fmod(value_204, 16.0)
                                                                                                            except ValueError:
                                                                                                                value_205 = float('nan')
                                                                                                        value_206 = value_203 - value_205
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_207 = float('nan') if value_206 == 0.0 or math.isnan(value_206) else math.copysign(float('inf'), value_206 * math.copysign(1.0, 16.0))
                                                                                                        else:
                                                                                                            value_207 = value_206 / 16.0
                                                                                                        value_208 = value_207
                                                                                                        if math.isnan(value_208):
                                                                                                            value_208 = 0
                                                                                                        elif math.isinf(value_208):
                                                                                                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                                                                                        else:
                                                                                                            value_208 = int(value_208)
                                                                                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                                                                                        if value_209 < 0 or value_209 >= len(value_202.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_210 = value_202.cells[value_209].get()
                                                                                                        value_211 = value_200.capacity
                                                                                                        try:
                                                                                                            value_200.cells.append(_Cell(value_210))
                                                                                                            value_212 = len(value_200.cells)
                                                                                                            value_200.capacity = value_211 if value_212 <= value_211 else max(value_212, max(1, value_211 * 2))
                                                                                                            if value_200.capacity != value_211:
                                                                                                                value_200.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_213 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_213)
                                                                                                        if value_213 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_214 = value_213.get()
                                                                                                        _stmt_stack[-1].append(value_214)
                                                                                                        value_215 = (value_214._fields[0].get() if value_214._addressed & (1 << 0) else value_214._fields[0])
                                                                                                        _stmt_stack[-1].append(value_215)
                                                                                                        if value_215 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_216 = value_215.get()
                                                                                                        _stmt_stack[-1].append(value_216)
                                                                                                        value_217 = local_t2p_l92_887e886a3b_9.get()
                                                                                                        _stmt_stack[-1].append(value_217)
                                                                                                        if value_217 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_218 = value_217.get()
                                                                                                        _stmt_stack[-1].append(value_218)
                                                                                                        value_219 = local_t2p_l94_457d2acd90_31
                                                                                                        if 16.0 == 0.0:
                                                                                                            value_220 = float('nan')
                                                                                                        else:
                                                                                                            try:
                                                                                                                value_220 = math.fmod(value_219, 16.0)
                                                                                                            except ValueError:
                                                                                                                value_220 = float('nan')
                                                                                                        value_221 = value_220
                                                                                                        if math.isnan(value_221):
                                                                                                            value_221 = 0
                                                                                                        elif math.isinf(value_221):
                                                                                                            value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                                                                                        else:
                                                                                                            value_221 = int(value_221)
                                                                                                        value_222 = int(value_221) & ((1 << 64) - 1)
                                                                                                        if value_222 < 0 or value_222 >= len(value_218.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_223 = value_218.cells[value_222].get()
                                                                                                        value_224 = value_216.capacity
                                                                                                        try:
                                                                                                            value_216.cells.append(_Cell(value_223))
                                                                                                            value_225 = len(value_216.cells)
                                                                                                            value_216.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                                                                                                            if value_216.capacity != value_224:
                                                                                                                value_216.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_226 = local_t2p_l89_8ab40717a2_0.get()
                                                                                                        _stmt_stack[-1].append(value_226)
                                                                                                        if value_226 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_227 = value_226.get()
                                                                                                        _stmt_stack[-1].append(value_227)
                                                                                                        value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                                                                                                        _stmt_stack[-1].append(value_228)
                                                                                                        if value_228 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_229 = value_228.get()
                                                                                                        _stmt_stack[-1].append(value_229)
                                                                                                        value_230 = local_t2p_l94_457d2acd90_31
                                                                                                        value_231 = value_229.capacity
                                                                                                        try:
                                                                                                            value_229.cells.append(_Cell(value_230))
                                                                                                            value_232 = len(value_229.cells)
                                                                                                            value_229.capacity = value_231 if value_232 <= value_231 else max(value_232, max(1, value_231 * 2))
                                                                                                            if value_229.capacity != value_231:
                                                                                                                value_229.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                        value_190()
                                            value_58()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_233 = local_t2p_l93_bae8f70828_16
                                value_234 = value_233 + 1.0
                                local_t2p_l93_bae8f70828_16 = value_234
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
                value_235 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_235)
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235.get()
                _stmt_stack[-1].append(value_236)
                value_237 = (value_236._fields[0].get() if value_236._addressed & (1 << 0) else value_236._fields[0])
                _stmt_stack[-1].append(value_237)
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237.get()
                _stmt_stack[-1].append(value_238)
                value_239 = value_238.capacity
                try:
                    value_238.cells.append(_Cell(34.0))
                    value_240 = len(value_238.cells)
                    value_238.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                    if value_238.capacity != value_239:
                        value_238.owner = object()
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

_linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870 = False
def fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, local_t2p_l95_83189293b8_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_constructorName_11818____938de3b870"
    global _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870 = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("constructor")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l96_15cb31a92e_5 = value_5
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l96_15cb31a92e_5
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    with _roots.heap.scope_context:
                        try:
                            value_10 = local_t2p_l96_15cb31a92e_5
                            if value_10.tag != 7:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            value_14 = _storage._copy_1ace6f09ebc9cd(value_13, False)
                            local_t2p_l97_710aa6b62f_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l97_710aa6b62f_14
                            value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                            value_18 = value_17 == 4
                            if value_18:
                                try:
                                    value_19 = local_t2p_l97_710aa6b62f_14
                                    if value_19.tag != 4:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.cells[0].get()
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
                            value_21 = local_t2p_l97_710aa6b62f_14
                            value_22 = _storage._read_tag_1ace6f09ebc9cd(value_21, _roots.operands[-1])
                            value_23 = value_22 == 5
                            if value_23:
                                try:
                                    value_24 = local_t2p_l97_710aa6b62f_14
                                    if value_24.tag != 5:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.cells[0].get()
                                    return value_25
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
                            value_26 = local_t2p_l97_710aa6b62f_14
                            value_27 = _storage._read_tag_1ace6f09ebc9cd(value_26, _roots.operands[-1])
                            value_28 = value_27 == 10
                            if value_28:
                                try:
                                    value_29 = local_t2p_l97_710aa6b62f_14
                                    if value_29.tag != 10:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.cells[0].get()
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
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l97_710aa6b62f_14
                            value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, _roots.operands[-1])
                            value_33 = value_32 == 11
                            if value_33:
                                try:
                                    value_34 = local_t2p_l97_710aa6b62f_14
                                    if value_34.tag != 11:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.cells[0].get()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7 = False
def fn_t2p_rt_json_ts_circular_12319____35d54cc8b7(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2):
    "Generated function: fn_t2p_rt_json_ts_circular_12319____35d54cc8b7"
    global _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7, unit_232313f05355
    if not _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7 = True
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l101_11840e347f_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l102_cfdbf1cea5_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l102_cfdbf1cea5_4
                            value_7 = local_t2p_l98_fb80d8a83a_0.get()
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
                                value_16 = local_t2p_l98_fb80d8a83a_0.get()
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
                                value_20 = local_t2p_l102_cfdbf1cea5_4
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
                                value_24 = local_t2p_l99_92f082e013_1.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._equal_e18b50ad06c684(value_23, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l102_cfdbf1cea5_4
                                        local_t2p_l101_11840e347f_3 = value_26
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
                                value_27 = local_t2p_l102_cfdbf1cea5_4
                                value_28 = value_27 + 1.0
                                local_t2p_l102_cfdbf1cea5_4 = value_28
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
                value_29 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l101_11840e347f_3
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35].get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, value_37)
                value_39 = value_38 + "'"
                value_40 = "Converting circular structure to JSON\n    --> starting at object with constructor '" + value_39
                local_t2p_l103_c6600a5705_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_42 = local_t2p_l101_11840e347f_3
                    value_43 = value_42 + 1.0
                    local_t2p_l104_7e36effbcb_43 = value_43
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_45 = local_t2p_l104_7e36effbcb_43
                            value_46 = local_t2p_l98_fb80d8a83a_0.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = len(value_49.cells)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            value_52 = float(value_51)
                            value_53 = value_45 < value_52
                            value_54 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l103_c6600a5705_40
                                value_56 = local_t2p_l98_fb80d8a83a_0.get()
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = (value_57._fields[7].get() if value_57._addressed & (1 << 7) else value_57._fields[7])
                                _stmt_stack[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l104_7e36effbcb_43
                                value_61 = value_60
                                if math.isnan(value_61):
                                    value_61 = 0
                                elif math.isinf(value_61):
                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                else:
                                    value_61 = int(value_61)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                if value_62 < 0 or value_62 >= len(value_59.cells):
                                    raise PortableFault(1, None)
                                value_63 = value_59.cells[value_62].get()
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, value_64)
                                value_66 = "\n    |     " + value_65
                                value_67 = local_t2p_l98_fb80d8a83a_0.get()
                                _stmt_stack[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l104_7e36effbcb_43
                                value_72 = value_71
                                if math.isnan(value_72):
                                    value_72 = 0
                                elif math.isinf(value_72):
                                    value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                else:
                                    value_72 = int(value_72)
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                if value_73 < 0 or value_73 >= len(value_70.cells):
                                    raise PortableFault(1, None)
                                value_74 = value_70.cells[value_73].get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, value_75)
                                value_77 = value_76 + "'"
                                value_78 = " -> object with constructor '" + value_77
                                value_79 = value_66 + value_78
                                value_80 = value_55 + value_79
                                local_t2p_l103_c6600a5705_40 = value_80
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_81 = local_t2p_l104_7e36effbcb_43
                                value_82 = value_81 + 1.0
                                local_t2p_l104_7e36effbcb_43 = value_82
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
                value_83 = local_t2p_l103_c6600a5705_40
                value_84 = local_t2p_l100_b145b592de_2.get()
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, value_85)
                value_87 = value_86 + " closes the circle"
                value_88 = "\n    --- " + value_87
                value_89 = value_83 + value_88
                local_t2p_l103_c6600a5705_40 = value_89
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l103_c6600a5705_40
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_91)
                _stmt_stack[-1].append(value_92)
                _roots.operands[0].append(value_92)
                return value_92
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, local_t2p_l105_94afa48e74_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_describeKey_12905____8071582044"
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l105_94afa48e74_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l106_ce297db04e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l106_ce297db04e_5)
                    value_8 = value_7
                local_t2p_l107_4e12ac27c8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l107_4e12ac27c8_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                local_t2p_l108_d9cd7b3475_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l109_9cb708f1bd_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l109_9cb708f1bd_16
                            value_19 = local_t2p_l107_4e12ac27c8_8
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
                                value_26 = local_t2p_l107_4e12ac27c8_8
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l109_9cb708f1bd_16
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
                                    value_34 = local_t2p_l107_4e12ac27c8_8
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l109_9cb708f1bd_16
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
                                        local_t2p_l108_d9cd7b3475_15 = False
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
                                value_41 = local_t2p_l109_9cb708f1bd_16
                                value_42 = value_41 + 1.0
                                local_t2p_l109_9cb708f1bd_16 = value_42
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
                value_43 = local_t2p_l108_d9cd7b3475_15
                if value_43:
                    value_45 = local_t2p_l105_94afa48e74_0.get()
                    value_46 = value_45 + ""
                    value_47 = "index " + value_46
                    value_44 = value_47
                else:
                    value_48 = local_t2p_l105_94afa48e74_0.get()
                    value_49 = value_48 + "'"
                    value_50 = "property '" + value_49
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

_linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef = False
def fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3) -> bool:
    "Generated function: fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef"
    global _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef, unit_232313f05355, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef = True
    with state._heap.frame(state, (local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l113_2af19f2002_3.get()
                local_t2p_l114_c1b047f1d0_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l114_c1b047f1d0_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l114_c1b047f1d0_5.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("toJSON")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l115_7d3eede67d_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l115_7d3eede67d_13
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_16)
                            if value_17:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l115_7d3eede67d_13
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l114_c1b047f1d0_5.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_22 = local_t2p_l112_d2555c70f0_2.get()
                                            value_23 = value_22
                                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                            value_25 = _Cell(value_24)
                                            value_26 = _Vector([value_25], 1)
                                            local_t2p_l116_1b5eaeac14_26 = _roots.bind(_Cell(value_26))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_28 = _roots.keep(local_t2p_l116_1b5eaeac14_26)
                                        value_29 = value_28
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_19, value_21, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l114_c1b047f1d0_5.value = value_31
                                except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l110_ea352cdc7a_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_35)
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l110_ea352cdc7a_0.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l111_90fcc95819_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = local_t2p_l112_d2555c70f0_2.get()
                                value_44 = value_43
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                value_46 = _Cell(value_45)
                                value_47 = local_t2p_l114_c1b047f1d0_5.get()
                                value_48 = _Cell(value_47)
                                value_49 = _Vector([value_46, value_48], 2)
                                local_t2p_l117_eddef7ff3e_49 = _roots.bind(_Cell(value_49))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l117_eddef7ff3e_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_40, value_42, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l114_c1b047f1d0_5.value = value_54
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l114_c1b047f1d0_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = value_55.tag
                value_57 = value_56 == 7
                if value_57:
                    with _roots.heap.scope_context:
                        try:
                            value_58 = local_t2p_l114_c1b047f1d0_5.get()
                            if value_58.tag != 7:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_61 = (value_60._fields[5].get() if value_60._addressed & (1 << 5) else value_60._fields[5])
                            value_62 = _storage._copy_1ace6f09ebc9cd(value_61, False)
                            local_t2p_l118_0f6ac37989_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_62)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l118_0f6ac37989_62
                            value_65 = _storage._read_tag_1ace6f09ebc9cd(value_64, _roots.operands[-1])
                            value_66 = value_65 == 21
                            value_67 = value_66
                            if value_66:
                                value_68 = local_t2p_l118_0f6ac37989_62
                                if value_68.tag != 21:
                                    raise PortableFault(1, None)
                                value_69 = value_68.cells[0].get()
                                _stmt_stack[-1].append(value_69)
                                value_70 = value_69.tag
                                value_71 = value_70 != 6
                                value_67 = value_71
                            if value_67:
                                try:
                                    value_72 = local_t2p_l118_0f6ac37989_62
                                    if value_72.tag != 21:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.cells[0].get()
                                    local_t2p_l114_c1b047f1d0_5.value = value_73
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
                    value_74 = local_t2p_l114_c1b047f1d0_5.get()
                    value_75 = value_74.tag
                    local_t2p_l119_ee62bc8e3f_75 = value_75
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_77 = local_t2p_l119_ee62bc8e3f_75
                    value_78 = value_77 == 1
                    if value_78:
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l110_ea352cdc7a_0.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell("null")
                            _stmt_stack[-1].append(value_81)
                            value_82 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_80, value_81)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_83 = local_t2p_l119_ee62bc8e3f_75
                            value_84 = value_83 == 2
                            if value_84:
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l110_ea352cdc7a_0.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l114_c1b047f1d0_5.get()
                                    _stmt_stack[-1].append(value_87)
                                    if value_87.tag != 2:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._read(0)
                                    if value_88:
                                        value_89 = "true"
                                    else:
                                        value_89 = "false"
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_86, value_90)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_92 = local_t2p_l119_ee62bc8e3f_75
                                    value_93 = value_92 == 5
                                    if value_93:
                                        def value_94():
                                            nonlocal local_t2p_l119_ee62bc8e3f_75
                                            _stmt_stack.append([])
                                            try:
                                                value_95 = local_t2p_l110_ea352cdc7a_0.get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l114_c1b047f1d0_5.get()
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, value_96, value_100)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_94()
                                    else:
                                        def value_102():
                                            nonlocal local_t2p_l119_ee62bc8e3f_75
                                            with _roots.heap.statement_context:
                                                value_103 = local_t2p_l119_ee62bc8e3f_75
                                                value_104 = value_103 == 4
                                                if value_104:
                                                    with _roots.heap.statement_context:
                                                        value_105 = local_t2p_l110_ea352cdc7a_0.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l114_c1b047f1d0_5.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        if value_107.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_108 = value_107._read(0)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, value_106, value_109)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(True)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_111 = local_t2p_l119_ee62bc8e3f_75
                                                        value_112 = value_111 == 3
                                                        if value_112:
                                                            with _roots.heap.statement_context:
                                                                value_113 = local_t2p_l114_c1b047f1d0_5.get()
                                                                _stmt_stack[-1].append(value_113)
                                                                if value_113.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_114 = value_113._read(0)
                                                                value_115 = local_t2p_l114_c1b047f1d0_5.get()
                                                                _stmt_stack[-1].append(value_115)
                                                                if value_115.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115._read(0)
                                                                value_117 = value_114 != value_116
                                                                value_118 = value_117
                                                                if not value_117:
                                                                    value_119 = local_t2p_l114_c1b047f1d0_5.get()
                                                                    _stmt_stack[-1].append(value_119)
                                                                    if value_119.tag != 3:
                                                                        raise PortableFault(1, None)
                                                                    value_120 = value_119._read(0)
                                                                    if 0.0 == 0.0:
                                                                        value_121 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                                    else:
                                                                        value_121 = 1.0 / 0.0
                                                                    value_122 = value_120 == value_121
                                                                    value_118 = value_122
                                                                value_123 = value_118
                                                                if not value_118:
                                                                    value_124 = local_t2p_l114_c1b047f1d0_5.get()
                                                                    _stmt_stack[-1].append(value_124)
                                                                    if value_124.tag != 3:
                                                                        raise PortableFault(1, None)
                                                                    value_125 = value_124._read(0)
                                                                    value_126 = -(1.0)
                                                                    if 0.0 == 0.0:
                                                                        value_127 = float('nan') if value_126 == 0.0 or math.isnan(value_126) else math.copysign(float('inf'), value_126 * math.copysign(1.0, 0.0))
                                                                    else:
                                                                        value_127 = value_126 / 0.0
                                                                    value_128 = value_125 == value_127
                                                                    value_123 = value_128
                                                                if value_123:
                                                                    with _roots.heap.statement_context:
                                                                        value_129 = local_t2p_l110_ea352cdc7a_0.get()
                                                                        _stmt_stack[-1].append(value_129)
                                                                        value_130 = _Cell(value_129)
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = _Cell("null")
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_130, value_131)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_133 = local_t2p_l110_ea352cdc7a_0.get()
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_135 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                if value_135.tag != 3:
                                                                                    raise PortableFault(1, None)
                                                                                value_136 = value_135._read(0)
                                                                                local_t2p_l120_83e9545801_136 = value_136
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_138 = local_t2p_l120_83e9545801_136
                                                                            value_139 = value_138 == 0.0
                                                                            if value_139:
                                                                                value_140 = "0"
                                                                            else:
                                                                                value_141 = local_t2p_l120_83e9545801_136
                                                                                value_142 = _roots.keep(_t2p_float_text(value_141, 64, "Decimal"))
                                                                                value_140 = value_142
                                                                            value_143 = _roots.keep(value_140)
                                                                        value_144 = value_143 + ""
                                                                        value_145 = "" + value_144
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_134, value_146)
                                                            with _roots.heap.statement_context:
                                                                raise _Return(True)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_148 = local_t2p_l119_ee62bc8e3f_75
                                                                value_149 = value_148 == 6
                                                                value_150 = value_149
                                                                if not value_149:
                                                                    value_151 = local_t2p_l119_ee62bc8e3f_75
                                                                    value_152 = value_151 == 0
                                                                    value_150 = value_152
                                                                if value_150:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(False)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_153 = local_t2p_l119_ee62bc8e3f_75
                                                                        value_154 = value_153 == 8
                                                                        if value_154:
                                                                            with _roots.heap.statement_context:
                                                                                value_155 = _Cell("Do not know how to serialize a BigInt")
                                                                                _stmt_stack[-1].append(value_155)
                                                                                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_155)
                                                                                _stmt_stack[-1].append(value_156)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(False)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_157 = local_t2p_l119_ee62bc8e3f_75
                                                                                value_158 = value_157 == 7
                                                                                if value_158:
                                                                                    def value_159():
                                                                                        nonlocal local_t2p_l119_ee62bc8e3f_75
                                                                                        with _roots.heap.statement_context:
                                                                                            value_160 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                            _stmt_stack[-1].append(value_160)
                                                                                            value_161 = _Cell(value_160)
                                                                                            _stmt_stack[-1].append(value_161)
                                                                                            value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_161)
                                                                                            if value_162:
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return(False)
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            try:
                                                                                                local_t2p_l121_e79894b9e9_162 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_164 = local_t2p_l121_e79894b9e9_162
                                                                                                        value_165 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                        if value_165 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_166 = value_165.get()
                                                                                                        value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
                                                                                                        if value_167 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_168 = value_167.get()
                                                                                                        value_169 = len(value_168.cells)
                                                                                                        value_170 = int(value_169) & ((1 << 64) - 1)
                                                                                                        value_171 = float(value_170)
                                                                                                        value_172 = value_164 < value_171
                                                                                                        value_173 = value_172
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_173:
                                                                                                        break
                                                                                                    try:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_174 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                            _stmt_stack[-1].append(value_174)
                                                                                                            if value_174 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_175 = value_174.get()
                                                                                                            _stmt_stack[-1].append(value_175)
                                                                                                            value_176 = (value_175._fields[6].get() if value_175._addressed & (1 << 6) else value_175._fields[6])
                                                                                                            _stmt_stack[-1].append(value_176)
                                                                                                            if value_176 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_177 = value_176.get()
                                                                                                            _stmt_stack[-1].append(value_177)
                                                                                                            value_178 = local_t2p_l121_e79894b9e9_162
                                                                                                            value_179 = value_178
                                                                                                            if math.isnan(value_179):
                                                                                                                value_179 = 0
                                                                                                            elif math.isinf(value_179):
                                                                                                                value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                                                                                            else:
                                                                                                                value_179 = int(value_179)
                                                                                                            value_180 = int(value_179) & ((1 << 64) - 1)
                                                                                                            if value_180 < 0 or value_180 >= len(value_177.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_181 = value_177.cells[value_180].get()
                                                                                                            _stmt_stack[-1].append(value_181)
                                                                                                            value_182 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                                            _stmt_stack[-1].append(value_182)
                                                                                                            value_183 = _storage._equal_e18b50ad06c684(value_181, value_182)
                                                                                                            if value_183:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_184 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                                    _stmt_stack[-1].append(value_184)
                                                                                                                    value_185 = _Cell(value_184)
                                                                                                                    _stmt_stack[-1].append(value_185)
                                                                                                                    value_186 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                                                    _stmt_stack[-1].append(value_186)
                                                                                                                    value_187 = _Cell(value_186)
                                                                                                                    _stmt_stack[-1].append(value_187)
                                                                                                                    value_188 = local_t2p_l112_d2555c70f0_2.get()
                                                                                                                    value_189 = _Cell(value_188)
                                                                                                                    _stmt_stack[-1].append(value_189)
                                                                                                                    value_190 = fn_t2p_rt_json_ts_circular_12319____35d54cc8b7(state, value_185, value_187, value_189)
                                                                                                                    _stmt_stack[-1].append(value_190)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    raise _Return(False)
                                                                                                            else:
                                                                                                                pass
                                                                                                    except _Continue:
                                                                                                        pass
                                                                                                    except _Break:
                                                                                                        break
                                                                                                    try:
                                                                                                        try:
                                                                                                            value_191 = local_t2p_l121_e79894b9e9_162
                                                                                                            value_192 = value_191 + 1.0
                                                                                                            local_t2p_l121_e79894b9e9_162 = value_192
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
                                                                                            value_193 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                            _stmt_stack[-1].append(value_193)
                                                                                            if value_193 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_194 = value_193.get()
                                                                                            _stmt_stack[-1].append(value_194)
                                                                                            value_195 = (value_194._fields[6].get() if value_194._addressed & (1 << 6) else value_194._fields[6])
                                                                                            _stmt_stack[-1].append(value_195)
                                                                                            if value_195 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_196 = value_195.get()
                                                                                            _stmt_stack[-1].append(value_196)
                                                                                            value_197 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                            _stmt_stack[-1].append(value_197)
                                                                                            value_198 = value_196.capacity
                                                                                            try:
                                                                                                value_196.cells.append(_Cell(value_197))
                                                                                                value_199 = len(value_196.cells)
                                                                                                value_196.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
                                                                                                if value_196.capacity != value_198:
                                                                                                    value_196.owner = object()
                                                                                            except (MemoryError, OverflowError):
                                                                                                raise PortableFault(1, None)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_200 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                            _stmt_stack[-1].append(value_200)
                                                                                            if value_200 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_201 = value_200.get()
                                                                                            _stmt_stack[-1].append(value_201)
                                                                                            value_202 = (value_201._fields[7].get() if value_201._addressed & (1 << 7) else value_201._fields[7])
                                                                                            _stmt_stack[-1].append(value_202)
                                                                                            if value_202 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_203 = value_202.get()
                                                                                            _stmt_stack[-1].append(value_203)
                                                                                            value_204 = local_t2p_l112_d2555c70f0_2.get()
                                                                                            value_205 = value_203.capacity
                                                                                            try:
                                                                                                value_203.cells.append(_Cell(value_204))
                                                                                                value_206 = len(value_203.cells)
                                                                                                value_203.capacity = value_205 if value_206 <= value_205 else max(value_206, max(1, value_205 * 2))
                                                                                                if value_203.capacity != value_205:
                                                                                                    value_203.owner = object()
                                                                                            except (MemoryError, OverflowError):
                                                                                                raise PortableFault(1, None)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_207 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                            _stmt_stack[-1].append(value_207)
                                                                                            if value_207.tag != 7:
                                                                                                raise PortableFault(1, None)
                                                                                            value_208 = value_207._read(0)
                                                                                            _stmt_stack[-1].append(value_208)
                                                                                            if value_208 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_209 = value_208.get()
                                                                                            _stmt_stack[-1].append(value_209)
                                                                                            value_210 = (value_209._fields[5].get() if value_209._addressed & (1 << 5) else value_209._fields[5])
                                                                                            _stmt_stack[-1].append(value_210)
                                                                                            value_211 = _storage._read_tag_1ace6f09ebc9cd(value_210, _roots.operands[-1])
                                                                                            value_212 = value_211 == 3
                                                                                            if value_212:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_213 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_213)
                                                                                                    value_214 = _Cell(value_213)
                                                                                                    _stmt_stack[-1].append(value_214)
                                                                                                    value_215 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                                    _stmt_stack[-1].append(value_215)
                                                                                                    value_216 = _Cell(value_215)
                                                                                                    _stmt_stack[-1].append(value_216)
                                                                                                    value_217 = fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53(state, value_214, value_216)
                                                                                            else:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_218 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                    value_219 = _Cell(value_218)
                                                                                                    _stmt_stack[-1].append(value_219)
                                                                                                    value_220 = local_t2p_l114_c1b047f1d0_5.get()
                                                                                                    _stmt_stack[-1].append(value_220)
                                                                                                    value_221 = _Cell(value_220)
                                                                                                    _stmt_stack[-1].append(value_221)
                                                                                                    value_222 = fn_t2p_rt_json_ts_serializeObject_14844____694b72764f(state, value_219, value_221)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_223 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                            _stmt_stack[-1].append(value_223)
                                                                                            if value_223 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_224 = value_223.get()
                                                                                            _stmt_stack[-1].append(value_224)
                                                                                            value_225 = (value_224._fields[6].get() if value_224._addressed & (1 << 6) else value_224._fields[6])
                                                                                            _stmt_stack[-1].append(value_225)
                                                                                            if value_225 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_226 = value_225.get()
                                                                                            _stmt_stack[-1].append(value_226)
                                                                                            value_227 = len(value_226.cells)
                                                                                            value_228 = int(value_227) & ((1 << 64) - 1)
                                                                                            value_229 = value_228 > 0
                                                                                            if value_229:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_230 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_230)
                                                                                                    if value_230 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_231 = value_230.get()
                                                                                                    _stmt_stack[-1].append(value_231)
                                                                                                    value_232 = (value_231._fields[6].get() if value_231._addressed & (1 << 6) else value_231._fields[6])
                                                                                                    _stmt_stack[-1].append(value_232)
                                                                                                    value_233 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_233)
                                                                                                    if value_233 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_234 = value_233.get()
                                                                                                    _stmt_stack[-1].append(value_234)
                                                                                                    value_235 = (value_234._fields[6].get() if value_234._addressed & (1 << 6) else value_234._fields[6])
                                                                                                    _stmt_stack[-1].append(value_235)
                                                                                                    if value_235 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_236 = value_235.get()
                                                                                                    _stmt_stack[-1].append(value_236)
                                                                                                    value_237 = len(value_236.cells)
                                                                                                    value_238 = int(value_237) & ((1 << 64) - 1)
                                                                                                    value_239 = value_238 - 1
                                                                                                    value_240 = int(value_239) & ((1 << 64) - 1)
                                                                                                    if value_232 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_241 = value_232.get()
                                                                                                    _stmt_stack[-1].append(value_241)
                                                                                                    if value_240 < 0 or value_240 > len(value_241.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    for value_242 in value_241.cells[value_240:]:
                                                                                                        value_242.clear()
                                                                                                    del value_241.cells[value_240:]
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            value_243 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                            _stmt_stack[-1].append(value_243)
                                                                                            if value_243 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_244 = value_243.get()
                                                                                            _stmt_stack[-1].append(value_244)
                                                                                            value_245 = (value_244._fields[7].get() if value_244._addressed & (1 << 7) else value_244._fields[7])
                                                                                            _stmt_stack[-1].append(value_245)
                                                                                            if value_245 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_246 = value_245.get()
                                                                                            _stmt_stack[-1].append(value_246)
                                                                                            value_247 = len(value_246.cells)
                                                                                            value_248 = int(value_247) & ((1 << 64) - 1)
                                                                                            value_249 = value_248 > 0
                                                                                            if value_249:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_250 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_250)
                                                                                                    if value_250 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_251 = value_250.get()
                                                                                                    _stmt_stack[-1].append(value_251)
                                                                                                    value_252 = (value_251._fields[7].get() if value_251._addressed & (1 << 7) else value_251._fields[7])
                                                                                                    _stmt_stack[-1].append(value_252)
                                                                                                    value_253 = local_t2p_l110_ea352cdc7a_0.get()
                                                                                                    _stmt_stack[-1].append(value_253)
                                                                                                    if value_253 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_254 = value_253.get()
                                                                                                    _stmt_stack[-1].append(value_254)
                                                                                                    value_255 = (value_254._fields[7].get() if value_254._addressed & (1 << 7) else value_254._fields[7])
                                                                                                    _stmt_stack[-1].append(value_255)
                                                                                                    if value_255 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_256 = value_255.get()
                                                                                                    _stmt_stack[-1].append(value_256)
                                                                                                    value_257 = len(value_256.cells)
                                                                                                    value_258 = int(value_257) & ((1 << 64) - 1)
                                                                                                    value_259 = value_258 - 1
                                                                                                    value_260 = int(value_259) & ((1 << 64) - 1)
                                                                                                    if value_252 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_261 = value_252.get()
                                                                                                    _stmt_stack[-1].append(value_261)
                                                                                                    if value_260 < 0 or value_260 > len(value_261.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    for value_262 in value_261.cells[value_260:]:
                                                                                                        value_262.clear()
                                                                                                    del value_261.cells[value_260:]
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return(True)
                                                                                    value_159()
                                                                                else:
                                                                                    pass
                                        value_102()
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

_linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f = False
def fn_t2p_rt_json_ts_serializeObject_14844____694b72764f(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeObject_14844____694b72764f"
    global _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l122_6062ad4e09_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l124_90f030d837_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l122_6062ad4e09_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l122_6062ad4e09_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = local_t2p_l122_6062ad4e09_0.get()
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
                value_19 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                if value_21:
                    value_23 = local_t2p_l122_6062ad4e09_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                    _stmt_stack[-1].append(value_25)
                    value_22 = value_25
                else:
                    value_26 = local_t2p_l123_b768544202_1.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_22 = value_28
                local_t2p_l125_dfc203f750_28 = value_22
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_28)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l126_a538c967b7_29 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l122_6062ad4e09_0.get()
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
                value_35 = value_34.capacity
                try:
                    value_34.cells.append(_Cell(123.0))
                    value_36 = len(value_34.cells)
                    value_34.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                    if value_34.capacity != value_35:
                        value_34.owner = object()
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
                    local_t2p_l127_ca7e0756c7_36 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_38 = local_t2p_l127_ca7e0756c7_36
                            value_39 = local_t2p_l125_dfc203f750_28
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_38 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l122_6062ad4e09_0.get()
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                value_50 = len(value_49.cells)
                                value_51 = int(value_50) & ((1 << 64) - 1)
                                value_52 = float(value_51)
                                local_t2p_l128_3a025aedb1_52 = value_52
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l126_a538c967b7_29
                                if value_54:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = local_t2p_l122_6062ad4e09_0.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                        _stmt_stack[-1].append(value_57)
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = value_58.capacity
                                        try:
                                            value_58.cells.append(_Cell(44.0))
                                            value_60 = len(value_58.cells)
                                            value_58.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                                            if value_58.capacity != value_59:
                                                value_58.owner = object()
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
                                value_61 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                value_64 = value_63 != ""
                                if value_64:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l122_6062ad4e09_0.get()
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = value_68.capacity
                                        try:
                                            value_68.cells.append(_Cell(10.0))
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
                                    _stmt_stack.append([])
                                    try:
                                        value_71 = local_t2p_l122_6062ad4e09_0.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l122_6062ad4e09_0.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_72, value_76)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_78 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l125_dfc203f750_28
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l127_ca7e0756c7_36
                                value_83 = value_82
                                if math.isnan(value_83):
                                    value_83 = 0
                                elif math.isinf(value_83):
                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                else:
                                    value_83 = int(value_83)
                                value_84 = int(value_83) & ((1 << 64) - 1)
                                if value_84 < 0 or value_84 >= len(value_81.cells):
                                    raise PortableFault(1, None)
                                value_85 = value_81.cells[value_84].get()
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, value_79, value_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_88)
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                _stmt_stack[-1].append(value_89)
                                value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                _stmt_stack[-1].append(value_90)
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = value_91.capacity
                                try:
                                    value_91.cells.append(_Cell(58.0))
                                    value_93 = len(value_91.cells)
                                    value_91.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                                    if value_91.capacity != value_92:
                                        value_91.owner = object()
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
                                value_94 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_94)
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                value_97 = value_96 != ""
                                if value_97:
                                    _stmt_stack.append([])
                                    try:
                                        value_98 = local_t2p_l122_6062ad4e09_0.get()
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
                                        value_102 = value_101.capacity
                                        try:
                                            value_101.cells.append(_Cell(32.0))
                                            value_103 = len(value_101.cells)
                                            value_101.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                                            if value_101.capacity != value_102:
                                                value_101.owner = object()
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
                                value_104 = local_t2p_l122_6062ad4e09_0.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l123_b768544202_1.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l125_dfc203f750_28
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l127_ca7e0756c7_36
                                value_111 = value_110
                                if math.isnan(value_111):
                                    value_111 = 0
                                elif math.isinf(value_111):
                                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                else:
                                    value_111 = int(value_111)
                                value_112 = int(value_111) & ((1 << 64) - 1)
                                if value_112 < 0 or value_112 >= len(value_109.cells):
                                    raise PortableFault(1, None)
                                value_113 = value_109.cells[value_112].get()
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l123_b768544202_1.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l125_dfc203f750_28
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l127_ca7e0756c7_36
                                value_120 = value_119
                                if math.isnan(value_120):
                                    value_120 = 0
                                elif math.isinf(value_120):
                                    value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                else:
                                    value_120 = int(value_120)
                                value_121 = int(value_120) & ((1 << 64) - 1)
                                if value_121 < 0 or value_121 >= len(value_118.cells):
                                    raise PortableFault(1, None)
                                value_122 = value_118.cells[value_121].get()
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_105, value_107, value_114, value_125)
                                if value_126:
                                    try:
                                        local_t2p_l126_a538c967b7_29 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_127 = local_t2p_l122_6062ad4e09_0.get()
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_130 = value_129.get()
                                                value_131 = len(value_130.cells)
                                                value_132 = int(value_131) & ((1 << 64) - 1)
                                                value_133 = float(value_132)
                                                value_134 = local_t2p_l128_3a025aedb1_52
                                                value_135 = value_133 > value_134
                                                value_136 = value_135
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_136:
                                                break
                                            try:
                                                def value_137():
                                                    nonlocal local_t2p_l124_90f030d837_5, local_t2p_l126_a538c967b7_29, local_t2p_l127_ca7e0756c7_36, local_t2p_l128_3a025aedb1_52
                                                    with _roots.heap.statement_context:
                                                        value_138 = local_t2p_l122_6062ad4e09_0.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        if value_138 is None:
                                                            raise PortableFault(1, None)
                                                        value_139 = value_138.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                                                        _stmt_stack[-1].append(value_140)
                                                        if value_140 is None:
                                                            raise PortableFault(1, None)
                                                        value_141 = value_140.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = len(value_141.cells)
                                                        value_143 = int(value_142) & ((1 << 64) - 1)
                                                        value_144 = value_143 > 0
                                                        if value_144:
                                                            with _roots.heap.statement_context:
                                                                value_145 = local_t2p_l122_6062ad4e09_0.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                if value_145 is None:
                                                                    raise PortableFault(1, None)
                                                                value_146 = value_145.get()
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = local_t2p_l122_6062ad4e09_0.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                _stmt_stack[-1].append(value_150)
                                                                if value_150 is None:
                                                                    raise PortableFault(1, None)
                                                                value_151 = value_150.get()
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = len(value_151.cells)
                                                                value_153 = int(value_152) & ((1 << 64) - 1)
                                                                value_154 = value_153 - 1
                                                                value_155 = int(value_154) & ((1 << 64) - 1)
                                                                if value_147 is None:
                                                                    raise PortableFault(1, None)
                                                                value_156 = value_147.get()
                                                                _stmt_stack[-1].append(value_156)
                                                                if value_155 < 0 or value_155 > len(value_156.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_157 in value_156.cells[value_155:]:
                                                                    value_157.clear()
                                                                del value_156.cells[value_155:]
                                                        else:
                                                            pass
                                                value_137()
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
                                value_158 = local_t2p_l127_ca7e0756c7_36
                                value_159 = value_158 + 1.0
                                local_t2p_l127_ca7e0756c7_36 = value_159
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
                value_160 = local_t2p_l126_a538c967b7_29
                value_161 = value_160
                if value_160:
                    value_162 = local_t2p_l122_6062ad4e09_0.get()
                    _stmt_stack[-1].append(value_162)
                    if value_162 is None:
                        raise PortableFault(1, None)
                    value_163 = value_162.get()
                    _stmt_stack[-1].append(value_163)
                    value_164 = (value_163._fields[2].get() if value_163._addressed & (1 << 2) else value_163._fields[2])
                    value_165 = value_164 != ""
                    value_161 = value_165
                if value_161:
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_166)
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166.get()
                        _stmt_stack[-1].append(value_167)
                        value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l124_90f030d837_5
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_173, value_175)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_177 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_177)
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = (value_178._fields[0].get() if value_178._addressed & (1 << 0) else value_178._fields[0])
                _stmt_stack[-1].append(value_179)
                if value_179 is None:
                    raise PortableFault(1, None)
                value_180 = value_179.get()
                _stmt_stack[-1].append(value_180)
                value_181 = value_180.capacity
                try:
                    value_180.cells.append(_Cell(125.0))
                    value_182 = len(value_180.cells)
                    value_180.capacity = value_181 if value_182 <= value_181 else max(value_182, max(1, value_181 * 2))
                    if value_180.capacity != value_181:
                        value_180.owner = object()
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
                value_183 = None
                try:
                    value_185 = local_t2p_l122_6062ad4e09_0.get()
                    if value_185 is None:
                        raise PortableFault(1, None)
                    value_186 = value_185.get()
                    value_184 = value_186
                except PortableFault as value_187:
                    value_183 = value_187
                    value_184 = None
                value_188 = local_t2p_l124_90f030d837_5
                if value_183 is not None:
                    raise value_183
                value_184._cell(1).value = value_188
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53 = False
def fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53"
    global _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53 = True
    with state._heap.frame(state, (local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l129_56603719a4_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l131_8161343142_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l129_56603719a4_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l129_56603719a4_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = local_t2p_l129_56603719a4_0.get()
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
                value_19 = local_t2p_l130_57da4bd172_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_20)
                local_t2p_l132_5f21fb8a24_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l129_56603719a4_0.get()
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
                value_27 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(91.0))
                    value_28 = len(value_26.cells)
                    value_26.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_26.capacity != value_27:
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
                try:
                    local_t2p_l133_93c8fd8dd5_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l133_93c8fd8dd5_28
                            value_31 = local_t2p_l132_5f21fb8a24_21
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
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l133_93c8fd8dd5_28
                                value_35 = value_34 > 0.0
                                if value_35:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l129_56603719a4_0.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = value_39.capacity
                                        try:
                                            value_39.cells.append(_Cell(44.0))
                                            value_41 = len(value_39.cells)
                                            value_39.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_39.capacity != value_40:
                                                value_39.owner = object()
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
                                value_42 = local_t2p_l129_56603719a4_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                                value_45 = value_44 != ""
                                if value_45:
                                    with _roots.heap.statement_context:
                                        value_46 = local_t2p_l129_56603719a4_0.get()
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
                                            value_49.cells.append(_Cell(10.0))
                                            value_51 = len(value_49.cells)
                                            value_49.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                            if value_49.capacity != value_50:
                                                value_49.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l129_56603719a4_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l129_56603719a4_0.get()
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_53, value_57)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l129_56603719a4_0.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l130_57da4bd172_1.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    try:
                                        value_63 = local_t2p_l133_93c8fd8dd5_28
                                        local_t2p_l134_a802cd0be7_63 = value_63
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_65 = local_t2p_l134_a802cd0be7_63
                                    value_66 = value_65 == 0.0
                                    if value_66:
                                        value_67 = "0"
                                    else:
                                        value_68 = local_t2p_l134_a802cd0be7_63
                                        value_69 = _roots.keep(_t2p_float_text(value_68, 64, "Decimal"))
                                        value_67 = value_69
                                    value_70 = _roots.keep(value_67)
                                value_71 = value_70 + ""
                                value_72 = "" + value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l130_57da4bd172_1.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_76 = local_t2p_l133_93c8fd8dd5_28
                                        local_t2p_l135_096085a258_76 = value_76
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_78 = local_t2p_l135_096085a258_76
                                    value_79 = value_78 == 0.0
                                    if value_79:
                                        value_80 = "0"
                                    else:
                                        value_81 = local_t2p_l135_096085a258_76
                                        value_82 = _roots.keep(_t2p_float_text(value_81, 64, "Decimal"))
                                        value_80 = value_82
                                    value_83 = _roots.keep(value_80)
                                value_84 = value_83 + ""
                                value_85 = "" + value_84
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_60, value_62, value_73, value_88)
                                value_90 = not (value_89)
                                if value_90:
                                    with _roots.heap.statement_context:
                                        value_91 = local_t2p_l129_56603719a4_0.get()
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell("null")
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_92, value_93)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_95 = local_t2p_l133_93c8fd8dd5_28
                                value_96 = value_95 + 1.0
                                local_t2p_l133_93c8fd8dd5_28 = value_96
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
                value_97 = local_t2p_l132_5f21fb8a24_21
                value_98 = value_97 > 0.0
                value_99 = value_98
                if value_98:
                    value_100 = local_t2p_l129_56603719a4_0.get()
                    _stmt_stack[-1].append(value_100)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                    value_103 = value_102 != ""
                    value_99 = value_103
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l129_56603719a4_0.get()
                        _stmt_stack[-1].append(value_104)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                        _stmt_stack[-1].append(value_106)
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = value_107.capacity
                        try:
                            value_107.cells.append(_Cell(10.0))
                            value_109 = len(value_107.cells)
                            value_107.capacity = value_108 if value_109 <= value_108 else max(value_109, max(1, value_108 * 2))
                            if value_107.capacity != value_108:
                                value_107.owner = object()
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
                        value_110 = local_t2p_l129_56603719a4_0.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l131_8161343142_5
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_111, value_113)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_115 = local_t2p_l129_56603719a4_0.get()
                _stmt_stack[-1].append(value_115)
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                _stmt_stack[-1].append(value_117)
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = value_118.capacity
                try:
                    value_118.cells.append(_Cell(93.0))
                    value_120 = len(value_118.cells)
                    value_118.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                    if value_118.capacity != value_119:
                        value_118.owner = object()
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
                value_121 = None
                try:
                    value_123 = local_t2p_l129_56603719a4_0.get()
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123.get()
                    value_122 = value_124
                except PortableFault as value_125:
                    value_121 = value_125
                    value_122 = None
                value_126 = local_t2p_l131_8161343142_5
                if value_121 is not None:
                    raise value_121
                value_122._cell(1).value = value_126
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a = False
def fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a(state, local_t2p_l136_ae846fa7aa_0) -> str:
    "Generated function: fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a"
    global _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l136_ae846fa7aa_0.get()
                local_t2p_l137_81d478ef98_2 = _roots.bind(_Cell(value_2))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l137_81d478ef98_2.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                    value_13 = value_12 == 21
                    value_7 = value_13
                if value_7:
                    try:
                        value_14 = local_t2p_l137_81d478ef98_2.get()
                        if value_14.tag != 7:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                        if value_17.tag != 21:
                            raise PortableFault(1, None)
                        value_18 = value_17.cells[0].get()
                        local_t2p_l137_81d478ef98_2.value = value_18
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
                value_19 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = value_19.tag
                value_21 = value_20 == 3
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l137_81d478ef98_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_23)
                        local_t2p_l138_ca7e7b6362_24 = value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l138_ca7e7b6362_24
                        value_27 = value_26 > 10.0
                        if value_27:
                            try:
                                local_t2p_l138_ca7e7b6362_24 = 10.0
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
                        local_t2p_l139_5521bc3a57_27 = ""
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l140_e536a2cffc_28 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_30 = local_t2p_l140_e536a2cffc_28
                                    value_31 = local_t2p_l138_ca7e7b6362_24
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
                                    try:
                                        value_34 = local_t2p_l139_5521bc3a57_27
                                        value_35 = value_34 + " "
                                        local_t2p_l139_5521bc3a57_27 = value_35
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
                                        value_36 = local_t2p_l140_e536a2cffc_28
                                        value_37 = value_36 + 1.0
                                        local_t2p_l140_e536a2cffc_28 = value_37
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
                        value_38 = local_t2p_l139_5521bc3a57_27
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
                value_39 = local_t2p_l137_81d478ef98_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = value_39.tag
                value_41 = value_40 == 4
                if value_41:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l137_81d478ef98_2.get()
                                    if value_42.tag != 4:
                                        raise PortableFault(1, None)
                                    value_43 = value_42._read(0)
                                    value_44 = value_43.encode('utf-16-le')
                                    def value_45(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_46 = value_45(value_44)
                                    local_t2p_l141_870182163f_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l141_870182163f_46)
                                value_49 = value_48
                            local_t2p_l142_7614050236_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l142_7614050236_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l142_7614050236_49
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = 0.0
                            if math.isnan(value_53):
                                value_53 = 0
                            elif math.isinf(value_53):
                                value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                            else:
                                value_53 = int(value_53)
                            value_54 = int(value_53) & ((1 << 64) - 1)
                            value_55 = local_t2p_l142_7614050236_49
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = len(value_56.cells)
                            value_58 = int(value_57) & ((1 << 64) - 1)
                            value_59 = float(value_58)
                            value_60 = value_59 < 10.0
                            if value_60:
                                value_62 = local_t2p_l142_7614050236_49
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = len(value_63.cells)
                                value_65 = int(value_64) & ((1 << 64) - 1)
                                value_66 = float(value_65)
                                value_61 = value_66
                            else:
                                value_61 = 10.0
                            value_67 = value_61
                            if math.isnan(value_67):
                                value_67 = 0
                            elif math.isinf(value_67):
                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                            else:
                                value_67 = int(value_67)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            if value_54 < 0 or value_68 < value_54 or value_68 > len(value_52.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_69 = _roots.keep(bytearray())
                            for value_70 in range(value_54, value_68):
                                value_71 = _roots.keep(value_52.cells[value_70].get())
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

_linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf = False
def fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2):
    "Generated function: fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf"
    global _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2,)) as _roots:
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
                                local_t2p_l146_e0c98ecf34_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l146_e0c98ecf34_4)
                            value_7 = value_6
                        value_8 = local_t2p_l145_0cd52f4c23_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a(state, value_9)
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l147_f90dc91665_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l147_f90dc91665_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l148_6d4368a803_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l148_6d4368a803_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l149_a3697c3e83_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l149_a3697c3e83_20)
                            value_23 = value_22
                        value_24 = _roots.keep(Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(value_7, "", value_10, value_11, value_15, False, value_19, value_23))
                        local_t2p_l150_e87f8ce08f_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l150_e87f8ce08f_24)
                    value_27 = value_26
                local_t2p_l151_9fc4f6207a_27 = _roots.bind(_Cell(value_27))
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_30)
                if value_31:
                    try:
                        value_32 = None
                        try:
                            value_34 = local_t2p_l151_9fc4f6207a_27.get()
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_33 = value_35
                        except PortableFault as value_36:
                            value_32 = value_36
                            value_33 = None
                        value_37 = local_t2p_l144_afba9a0f90_1.get()
                        if value_32 is not None:
                            raise value_32
                        value_33._cell(3).value = value_37
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l144_afba9a0f90_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = value_38.tag
                        value_40 = value_39 == 7
                        value_41 = value_40
                        if value_40:
                            value_42 = local_t2p_l144_afba9a0f90_1.get()
                            _stmt_stack[-1].append(value_42)
                            if value_42.tag != 7:
                                raise PortableFault(1, None)
                            value_43 = value_42._read(0)
                            _stmt_stack[-1].append(value_43)
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                            _stmt_stack[-1].append(value_45)
                            value_46 = _storage._read_tag_1ace6f09ebc9cd(value_45, _roots.operands[-1])
                            value_47 = value_46 == 3
                            value_41 = value_47
                        if value_41:
                            try:
                                value_48 = None
                                try:
                                    value_50 = local_t2p_l151_9fc4f6207a_27.get()
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    value_49 = value_51
                                except PortableFault as value_52:
                                    value_48 = value_52
                                    value_49 = None
                                if value_48 is not None:
                                    raise value_48
                                value_49._cell(5).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l144_afba9a0f90_1.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_54)
                                local_t2p_l152_3241db987f_55 = value_55
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l153_32630c5be0_56 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_58 = local_t2p_l153_32630c5be0_56
                                            value_59 = local_t2p_l152_3241db987f_55
                                            value_60 = value_58 < value_59
                                            value_61 = value_60
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_61:
                                            break
                                        try:
                                            def value_62():
                                                nonlocal local_t2p_l152_3241db987f_55, local_t2p_l153_32630c5be0_56
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_63 = local_t2p_l144_afba9a0f90_1.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = local_t2p_l153_32630c5be0_56
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_64, value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        local_t2p_l154_d6377fcd0c_67 = _roots.bind(_Cell(value_67))
                                                    with _roots.heap.statement_context:
                                                        value_69 = local_t2p_l154_d6377fcd0c_67.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = value_69.tag
                                                        value_71 = value_70 == 7
                                                        value_72 = value_71
                                                        if value_71:
                                                            value_73 = local_t2p_l154_d6377fcd0c_67.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            if value_73.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_74 = value_73._read(0)
                                                            _stmt_stack[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _storage._read_tag_1ace6f09ebc9cd(value_76, _roots.operands[-1])
                                                            value_78 = value_77 == 21
                                                            value_72 = value_78
                                                        if value_72:
                                                            try:
                                                                value_79 = local_t2p_l154_d6377fcd0c_67.get()
                                                                if value_79.tag != 7:
                                                                    raise PortableFault(1, None)
                                                                value_80 = value_79._read(0)
                                                                if value_80 is None:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80.get()
                                                                value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
                                                                if value_82.tag != 21:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.cells[0].get()
                                                                local_t2p_l154_d6377fcd0c_67.value = value_83
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_84 = local_t2p_l154_d6377fcd0c_67.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = value_84.tag
                                                        value_86 = value_85 == 4
                                                        value_87 = value_86
                                                        if not value_86:
                                                            value_88 = local_t2p_l154_d6377fcd0c_67.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = value_88.tag
                                                            value_90 = value_89 == 3
                                                            value_87 = value_90
                                                        if value_87:
                                                            with _roots.heap.statement_context:
                                                                value_91 = local_t2p_l154_d6377fcd0c_67.get()
                                                                _stmt_stack[-1].append(value_91)
                                                                value_92 = _Cell(value_91)
                                                                _stmt_stack[-1].append(value_92)
                                                                value_93 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_92)
                                                                local_t2p_l155_a896252f35_93 = value_93
                                                            try:
                                                                local_t2p_l156_cfe87aebb9_94 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                try:
                                                                    local_t2p_l157_50fb04dc1b_95 = 0.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_97 = local_t2p_l157_50fb04dc1b_95
                                                                            value_98 = local_t2p_l151_9fc4f6207a_27.get()
                                                                            if value_98 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_99 = value_98.get()
                                                                            value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
                                                                            if value_100 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_101 = value_100.get()
                                                                            value_102 = len(value_101.cells)
                                                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                                                            value_104 = float(value_103)
                                                                            value_105 = value_97 < value_104
                                                                            value_106 = value_105
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_106:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_107 = local_t2p_l151_9fc4f6207a_27.get()
                                                                                _stmt_stack[-1].append(value_107)
                                                                                if value_107 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_108 = value_107.get()
                                                                                _stmt_stack[-1].append(value_108)
                                                                                value_109 = (value_108._fields[4].get() if value_108._addressed & (1 << 4) else value_108._fields[4])
                                                                                _stmt_stack[-1].append(value_109)
                                                                                if value_109 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_110 = value_109.get()
                                                                                _stmt_stack[-1].append(value_110)
                                                                                value_111 = local_t2p_l157_50fb04dc1b_95
                                                                                value_112 = value_111
                                                                                if math.isnan(value_112):
                                                                                    value_112 = 0
                                                                                elif math.isinf(value_112):
                                                                                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                                                                else:
                                                                                    value_112 = int(value_112)
                                                                                value_113 = int(value_112) & ((1 << 64) - 1)
                                                                                if value_113 < 0 or value_113 >= len(value_110.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_114 = value_110.cells[value_113].get()
                                                                                value_115 = local_t2p_l155_a896252f35_93
                                                                                value_116 = value_114 == value_115
                                                                                if value_116:
                                                                                    try:
                                                                                        local_t2p_l156_cfe87aebb9_94 = True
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
                                                                                value_117 = local_t2p_l157_50fb04dc1b_95
                                                                                value_118 = value_117 + 1.0
                                                                                local_t2p_l157_50fb04dc1b_95 = value_118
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
                                                                value_119 = local_t2p_l156_cfe87aebb9_94
                                                                value_120 = not (value_119)
                                                                if value_120:
                                                                    with _roots.heap.statement_context:
                                                                        value_121 = local_t2p_l151_9fc4f6207a_27.get()
                                                                        _stmt_stack[-1].append(value_121)
                                                                        if value_121 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_122 = value_121.get()
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = (value_122._fields[4].get() if value_122._addressed & (1 << 4) else value_122._fields[4])
                                                                        _stmt_stack[-1].append(value_123)
                                                                        if value_123 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_124 = value_123.get()
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = local_t2p_l155_a896252f35_93
                                                                        value_126 = value_124.capacity
                                                                        try:
                                                                            value_124.cells.append(_Cell(value_125))
                                                                            value_127 = len(value_124.cells)
                                                                            value_124.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                                                                            if value_124.capacity != value_126:
                                                                                value_124.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                            value_62()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_128():
                                                nonlocal local_t2p_l152_3241db987f_55, local_t2p_l153_32630c5be0_56
                                                try:
                                                    value_129 = local_t2p_l153_32630c5be0_56
                                                    value_130 = value_129 + 1.0
                                                    local_t2p_l153_32630c5be0_56 = value_130
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_128()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_131 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_131)
                local_t2p_l158_d72a5b5a82_131 = value_131
                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l158_d72a5b5a82_131
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("")
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_134, value_135, value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l151_9fc4f6207a_27.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l158_d72a5b5a82_131
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("")
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_140, value_142, value_143, value_145)
                value_147 = not (value_146)
                if value_147:
                    try:
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_148)
                        return value_148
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
                value_149 = local_t2p_l151_9fc4f6207a_27.get()
                _stmt_stack[-1].append(value_149)
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _stmt_stack[-1].append(value_150)
                value_151 = (value_150._fields[0].get() if value_150._addressed & (1 << 0) else value_150._fields[0])
                _stmt_stack[-1].append(value_151)
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = 0.0
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                value_155 = local_t2p_l151_9fc4f6207a_27.get()
                _stmt_stack[-1].append(value_155)
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                _stmt_stack[-1].append(value_157)
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157.get()
                _stmt_stack[-1].append(value_158)
                value_159 = len(value_158.cells)
                value_160 = int(value_159) & ((1 << 64) - 1)
                value_161 = float(value_160)
                value_162 = value_161
                if math.isnan(value_162):
                    value_162 = 0
                elif math.isinf(value_162):
                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                else:
                    value_162 = int(value_162)
                value_163 = int(value_162) & ((1 << 64) - 1)
                if value_154 < 0 or value_163 < value_154 or value_163 > len(value_152.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_164 = _roots.keep(bytearray())
                for value_165 in range(value_154, value_163):
                    value_166 = _roots.keep(value_152.cells[value_165].get())
                    if not (0 <= value_166 <= 65535) or int(value_166) != value_166:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_167 = int(value_166)
                    value_164.append(value_167 & 255)
                    value_164.append(value_167 >> 8)
                try:
                    value_168 = value_164.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_169 = value_168
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                _stmt_stack[-1].append(value_170)
                _roots.operands[0].append(value_170)
                return value_170
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb = False
def fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1):
    "Generated function: fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb"
    global _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l160_dba3228c45_1.get()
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
                    value_10 = local_t2p_l160_dba3228c45_1.get()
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
                    value_9 = value_14
                else:
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                local_t2p_l161_56399994a4_15 = value_9
                _roots.scopes[-1].append(local_t2p_l161_56399994a4_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 > 1.0
                if value_22:
                    value_24 = local_t2p_l160_dba3228c45_1.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 1.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    _stmt_stack[-1].append(value_28)
                    value_23 = value_28
                else:
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_23 = value_29
                local_t2p_l162_8080691cd2_29 = value_23
                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 > 2.0
                if value_36:
                    value_38 = local_t2p_l160_dba3228c45_1.get()
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = 2.0
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_42 = value_39.cells[value_41].get()
                    _stmt_stack[-1].append(value_42)
                    value_37 = value_42
                else:
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_43)
                    value_37 = value_43
                local_t2p_l163_2b47db7f96_43 = value_37
                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l161_56399994a4_15
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l162_8080691cd2_29
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l163_2b47db7f96_43
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, value_46, value_48, value_50)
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

_linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d = False
def fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d(state):
    "Generated function: fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d"
    global _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l164_eedf7b2887_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l164_eedf7b2887_4
                            value_7 = value_6.tag
                            value_8 = value_7 == 7
                            if value_8:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l164_eedf7b2887_4
                                    if value_9.tag != 7:
                                        raise PortableFault(1, None)
                                    value_10 = value_9._read(0)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell("parse")
                                    _stmt_stack[-1].append(value_12)
                                    def value_13():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_13()
                                        return _Function(fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031), (state, ))
                                    value_14 = _roots.keep(value_13())
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_11, value_12, value_15)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l164_eedf7b2887_4
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("stringify")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = local_t2p_l164_eedf7b2887_4
                            value_26 = value_25.tag
                            value_27 = value_26 == 7
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l164_eedf7b2887_4
                                    if value_28.tag != 7:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("JSON")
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_33 = local_t2p_l164_eedf7b2887_4
                            state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.value = value_33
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
                value_34 = state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.get()
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7 = False
def fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7(state):
    "Generated function: fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7"
    global _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116(state) -> str:
    "Generated function: fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "0123456789abcdef"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
