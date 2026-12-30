# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356637353734363633383566373437335f73353537343636333834343635363336663634363537323566333133393336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_remaining_43e3ece73f(self):
        return self._cell(1)

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(2)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(3)

def fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, local_t2p_l12462_fd9f4cdc50_0):
    "Generated function: fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca"
    with state._heap.frame(state, (local_t2p_l12462_fd9f4cdc50_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l12462_fd9f4cdc50_0.get()
                        local_t2p_l12463_d8dfd6c12f_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l12463_d8dfd6c12f_2
                        value_5 = local_t2p_l12463_d8dfd6c12f_2
                        value_6 = _roots.keep(len(value_5.encode('utf-8')))
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = _roots.keep(value_4.encode('utf-8'))
                        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
                            raise PortableFault(1, "t2p: invalid native filesystem request")
                        value_9 = _roots.keep([])
                        for value_10 in range(0, 0 + value_7):
                            value_11 = _roots.keep(value_8[value_10])
                            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid native filesystem request")
                            value_9.append(_Cell(float(value_11)))
                        value_12 = _roots.keep(_Vector(value_9, len(value_9)))
                        local_t2p_l12464_640d0621a3_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l12464_640d0621a3_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state):
    "Generated function: fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(0.0, 0.0, 128.0, 191.0)
                        local_t2p_l12465_3908626a3c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l12465_3908626a3c_1)
                    value_4 = value_3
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

def fn_t2p_rt_utf8_ts_scalar_646____a59a837417(state, local_t2p_l12466_b406a98f97_0, local_t2p_l12467_b236390e66_1) -> None:
    "Generated function: fn_t2p_rt_utf8_ts_scalar_646____a59a837417"
    with state._heap.frame(state, (local_t2p_l12466_b406a98f97_0, local_t2p_l12467_b236390e66_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l12467_b236390e66_1.get()
                value_4 = value_3 < 65536.0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l12466_b406a98f97_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l12467_b236390e66_1.get()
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
                    try:
                        value_10 = local_t2p_l12467_b236390e66_1.get()
                        value_11 = value_10 - 65536.0
                        local_t2p_l12468_836c2ff811_11 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l12466_b406a98f97_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l12468_836c2ff811_11
                        value_16 = local_t2p_l12468_836c2ff811_11
                        if 1024.0 == 0.0:
                            value_17 = float('nan')
                        else:
                            try:
                                value_17 = math.fmod(value_16, 1024.0)
                            except ValueError:
                                value_17 = float('nan')
                        value_18 = value_15 - value_17
                        if 1024.0 == 0.0:
                            value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 1024.0))
                        else:
                            value_19 = value_18 / 1024.0
                        value_20 = 55296.0 + value_19
                        value_21 = value_14.capacity
                        try:
                            value_14.cells.append(_Cell(value_20))
                            value_22 = len(value_14.cells)
                            value_14.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                            if value_14.capacity != value_21:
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
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l12466_b406a98f97_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l12468_836c2ff811_11
                        if 1024.0 == 0.0:
                            value_26 = float('nan')
                        else:
                            try:
                                value_26 = math.fmod(value_25, 1024.0)
                            except ValueError:
                                value_26 = float('nan')
                        value_27 = 56320.0 + value_26
                        value_28 = value_24.capacity
                        try:
                            value_24.cells.append(_Cell(value_27))
                            value_29 = len(value_24.cells)
                            value_24.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                            if value_24.capacity != value_28:
                                value_24.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, local_t2p_l12469_b66cd31062_0, local_t2p_l12470_3a22389c34_1, local_t2p_l12471_0d5d03b801_2) -> str:
    "Generated function: fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9"
    with state._heap.frame(state, (local_t2p_l12469_b66cd31062_0, local_t2p_l12470_3a22389c34_1, local_t2p_l12471_0d5d03b801_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l12472_a7faab183e_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l12472_a7faab183e_4)
                    value_7 = value_6
                local_t2p_l12473_431d2b6b9a_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l12474_99fd57cf00_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l12474_99fd57cf00_8
                            value_11 = local_t2p_l12470_3a22389c34_1.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            try:
                                value_18 = local_t2p_l12470_3a22389c34_1.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = local_t2p_l12474_99fd57cf00_8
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
                                local_t2p_l12475_72eca26849_23 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l12475_72eca26849_23
                                value_26 = value_25 < 0.0
                                value_27 = value_26
                                if not value_26:
                                    value_28 = local_t2p_l12475_72eca26849_23
                                    value_29 = value_28 > 255.0
                                    value_27 = value_29
                                value_30 = value_27
                                if not value_27:
                                    value_31 = local_t2p_l12475_72eca26849_23
                                    if 1.0 == 0.0:
                                        value_32 = float('nan')
                                    else:
                                        try:
                                            value_32 = math.fmod(value_31, 1.0)
                                        except ValueError:
                                            value_32 = float('nan')
                                    value_33 = value_32 != 0.0
                                    value_30 = value_33
                                if value_30:
                                    _stmt_stack.append([])
                                    try:
                                        raise PortableFault(1, "t2p: UTF8 decoder requires UInt8 values")
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_34 = local_t2p_l12469_b66cd31062_0.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                value_37 = value_36 != 0.0
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l12475_72eca26849_23
                                        value_39 = local_t2p_l12469_b66cd31062_0.get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_42 = value_38 < value_41
                                        value_43 = value_42
                                        if not value_42:
                                            value_44 = local_t2p_l12475_72eca26849_23
                                            value_45 = local_t2p_l12469_b66cd31062_0.get()
                                            _stmt_stack[-1].append(value_45)
                                            if value_45 is None:
                                                raise PortableFault(1, None)
                                            value_46 = value_45.get()
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                                            value_48 = value_44 > value_47
                                            value_43 = value_48
                                        if value_43:
                                            def value_49():
                                                nonlocal local_t2p_l12474_99fd57cf00_8, local_t2p_l12475_72eca26849_23
                                                with _roots.heap.statement_context:
                                                    value_50 = local_t2p_l12473_431d2b6b9a_7.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = value_51.capacity
                                                    try:
                                                        value_51.cells.append(_Cell(65533.0))
                                                        value_53 = len(value_51.cells)
                                                        value_51.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                                        if value_51.capacity != value_52:
                                                            value_51.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_54 = None
                                                    try:
                                                        value_56 = local_t2p_l12469_b66cd31062_0.get()
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        value_55 = value_57
                                                    except PortableFault as value_58:
                                                        value_54 = value_58
                                                        value_55 = None
                                                    if value_54 is not None:
                                                        raise value_54
                                                    value_55._cell(1).value = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_59 = None
                                                    try:
                                                        value_61 = local_t2p_l12469_b66cd31062_0.get()
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        value_60 = value_62
                                                    except PortableFault as value_63:
                                                        value_59 = value_63
                                                        value_60 = None
                                                    if value_59 is not None:
                                                        raise value_59
                                                    value_60._cell(0).value = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_64 = None
                                                    try:
                                                        value_66 = local_t2p_l12469_b66cd31062_0.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_65 = value_67
                                                    except PortableFault as value_68:
                                                        value_64 = value_68
                                                        value_65 = None
                                                    if value_64 is not None:
                                                        raise value_64
                                                    value_65._cell(2).value = 128.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_69 = None
                                                    try:
                                                        value_71 = local_t2p_l12469_b66cd31062_0.get()
                                                        if value_71 is None:
                                                            raise PortableFault(1, None)
                                                        value_72 = value_71.get()
                                                        value_70 = value_72
                                                    except PortableFault as value_73:
                                                        value_69 = value_73
                                                        value_70 = None
                                                    if value_69 is not None:
                                                        raise value_69
                                                    value_70._cell(3).value = 191.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_74 = local_t2p_l12474_99fd57cf00_8
                                                    value_75 = value_74 - 1.0
                                                    local_t2p_l12474_99fd57cf00_8 = value_75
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
                                            value_49()
                                        else:
                                            pass
                                    try:
                                        value_76 = None
                                        try:
                                            value_78 = local_t2p_l12469_b66cd31062_0.get()
                                            if value_78 is None:
                                                raise PortableFault(1, None)
                                            value_79 = value_78.get()
                                            value_77 = value_79
                                        except PortableFault as value_80:
                                            value_76 = value_80
                                            value_77 = None
                                        value_81 = local_t2p_l12469_b66cd31062_0.get()
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81.get()
                                        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                                        value_84 = value_83 * 64.0
                                        value_85 = local_t2p_l12475_72eca26849_23
                                        value_86 = value_84 + value_85
                                        value_87 = value_86 - 128.0
                                        if value_76 is not None:
                                            raise value_76
                                        value_77._cell(0).value = value_87
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_88 = None
                                        try:
                                            value_90 = local_t2p_l12469_b66cd31062_0.get()
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            value_89 = value_91
                                        except PortableFault as value_92:
                                            value_88 = value_92
                                            value_89 = None
                                        value_93 = local_t2p_l12469_b66cd31062_0.get()
                                        if value_93 is None:
                                            raise PortableFault(1, None)
                                        value_94 = value_93.get()
                                        value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                        value_96 = value_95 - 1.0
                                        if value_88 is not None:
                                            raise value_88
                                        value_89._cell(1).value = value_96
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_97 = None
                                        try:
                                            value_99 = local_t2p_l12469_b66cd31062_0.get()
                                            if value_99 is None:
                                                raise PortableFault(1, None)
                                            value_100 = value_99.get()
                                            value_98 = value_100
                                        except PortableFault as value_101:
                                            value_97 = value_101
                                            value_98 = None
                                        if value_97 is not None:
                                            raise value_97
                                        value_98._cell(2).value = 128.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_102 = None
                                        try:
                                            value_104 = local_t2p_l12469_b66cd31062_0.get()
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104.get()
                                            value_103 = value_105
                                        except PortableFault as value_106:
                                            value_102 = value_106
                                            value_103 = None
                                        if value_102 is not None:
                                            raise value_102
                                        value_103._cell(3).value = 191.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_107 = local_t2p_l12469_b66cd31062_0.get()
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                                        value_110 = value_109 == 0.0
                                        if value_110:
                                            def value_111():
                                                nonlocal local_t2p_l12474_99fd57cf00_8, local_t2p_l12475_72eca26849_23
                                                with _roots.heap.statement_context:
                                                    value_112 = local_t2p_l12473_431d2b6b9a_7.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = local_t2p_l12469_b66cd31062_0.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    if value_114 is None:
                                                        raise PortableFault(1, None)
                                                    value_115 = value_114.get()
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = fn_t2p_rt_utf8_ts_scalar_646____a59a837417(state, value_113, value_117)
                                                try:
                                                    value_119 = None
                                                    try:
                                                        value_121 = local_t2p_l12469_b66cd31062_0.get()
                                                        if value_121 is None:
                                                            raise PortableFault(1, None)
                                                        value_122 = value_121.get()
                                                        value_120 = value_122
                                                    except PortableFault as value_123:
                                                        value_119 = value_123
                                                        value_120 = None
                                                    if value_119 is not None:
                                                        raise value_119
                                                    value_120._cell(0).value = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_111()
                                        else:
                                            pass
                                else:
                                    with _roots.heap.statement_context:
                                        value_124 = local_t2p_l12475_72eca26849_23
                                        value_125 = value_124 < 128.0
                                        if value_125:
                                            def value_126():
                                                nonlocal local_t2p_l12474_99fd57cf00_8, local_t2p_l12475_72eca26849_23
                                                with _roots.heap.statement_context:
                                                    value_127 = local_t2p_l12473_431d2b6b9a_7.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    if value_127 is None:
                                                        raise PortableFault(1, None)
                                                    value_128 = value_127.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = local_t2p_l12475_72eca26849_23
                                                    value_130 = value_128.capacity
                                                    try:
                                                        value_128.cells.append(_Cell(value_129))
                                                        value_131 = len(value_128.cells)
                                                        value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                                                        if value_128.capacity != value_130:
                                                            value_128.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_126()
                                        else:
                                            def value_132():
                                                nonlocal local_t2p_l12474_99fd57cf00_8, local_t2p_l12475_72eca26849_23
                                                with _roots.heap.statement_context:
                                                    value_133 = local_t2p_l12475_72eca26849_23
                                                    value_134 = value_133 >= 194.0
                                                    value_135 = value_134
                                                    if value_134:
                                                        value_136 = local_t2p_l12475_72eca26849_23
                                                        value_137 = value_136 <= 223.0
                                                        value_135 = value_137
                                                    if value_135:
                                                        try:
                                                            value_138 = None
                                                            try:
                                                                value_140 = local_t2p_l12469_b66cd31062_0.get()
                                                                if value_140 is None:
                                                                    raise PortableFault(1, None)
                                                                value_141 = value_140.get()
                                                                value_139 = value_141
                                                            except PortableFault as value_142:
                                                                value_138 = value_142
                                                                value_139 = None
                                                            value_143 = local_t2p_l12475_72eca26849_23
                                                            value_144 = value_143 - 192.0
                                                            if value_138 is not None:
                                                                raise value_138
                                                            value_139._cell(0).value = value_144
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_145 = None
                                                            try:
                                                                value_147 = local_t2p_l12469_b66cd31062_0.get()
                                                                if value_147 is None:
                                                                    raise PortableFault(1, None)
                                                                value_148 = value_147.get()
                                                                value_146 = value_148
                                                            except PortableFault as value_149:
                                                                value_145 = value_149
                                                                value_146 = None
                                                            if value_145 is not None:
                                                                raise value_145
                                                            value_146._cell(1).value = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_150 = local_t2p_l12475_72eca26849_23
                                                            value_151 = value_150 >= 224.0
                                                            value_152 = value_151
                                                            if value_151:
                                                                value_153 = local_t2p_l12475_72eca26849_23
                                                                value_154 = value_153 <= 239.0
                                                                value_152 = value_154
                                                            if value_152:
                                                                try:
                                                                    value_155 = None
                                                                    try:
                                                                        value_157 = local_t2p_l12469_b66cd31062_0.get()
                                                                        if value_157 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_158 = value_157.get()
                                                                        value_156 = value_158
                                                                    except PortableFault as value_159:
                                                                        value_155 = value_159
                                                                        value_156 = None
                                                                    value_160 = local_t2p_l12475_72eca26849_23
                                                                    value_161 = value_160 - 224.0
                                                                    if value_155 is not None:
                                                                        raise value_155
                                                                    value_156._cell(0).value = value_161
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_162 = None
                                                                    try:
                                                                        value_164 = local_t2p_l12469_b66cd31062_0.get()
                                                                        if value_164 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_165 = value_164.get()
                                                                        value_163 = value_165
                                                                    except PortableFault as value_166:
                                                                        value_162 = value_166
                                                                        value_163 = None
                                                                    if value_162 is not None:
                                                                        raise value_162
                                                                    value_163._cell(1).value = 2.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_167 = None
                                                                    try:
                                                                        value_169 = local_t2p_l12469_b66cd31062_0.get()
                                                                        _stmt_stack[-1].append(value_169)
                                                                        if value_169 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_170 = value_169.get()
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_168 = value_170
                                                                    except PortableFault as value_171:
                                                                        value_167 = value_171
                                                                        value_168 = None
                                                                    value_172 = local_t2p_l12475_72eca26849_23
                                                                    value_173 = value_172 == 224.0
                                                                    if value_173:
                                                                        value_174 = 160.0
                                                                    else:
                                                                        value_174 = 128.0
                                                                    if value_167 is not None:
                                                                        raise value_167
                                                                    value_168._cell(2).value = value_174
                                                                with _roots.heap.statement_context:
                                                                    value_175 = None
                                                                    try:
                                                                        value_177 = local_t2p_l12469_b66cd31062_0.get()
                                                                        _stmt_stack[-1].append(value_177)
                                                                        if value_177 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_178 = value_177.get()
                                                                        _stmt_stack[-1].append(value_178)
                                                                        value_176 = value_178
                                                                    except PortableFault as value_179:
                                                                        value_175 = value_179
                                                                        value_176 = None
                                                                    value_180 = local_t2p_l12475_72eca26849_23
                                                                    value_181 = value_180 == 237.0
                                                                    if value_181:
                                                                        value_182 = 159.0
                                                                    else:
                                                                        value_182 = 191.0
                                                                    if value_175 is not None:
                                                                        raise value_175
                                                                    value_176._cell(3).value = value_182
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l12475_72eca26849_23
                                                                    value_184 = value_183 >= 240.0
                                                                    value_185 = value_184
                                                                    if value_184:
                                                                        value_186 = local_t2p_l12475_72eca26849_23
                                                                        value_187 = value_186 <= 244.0
                                                                        value_185 = value_187
                                                                    if value_185:
                                                                        try:
                                                                            value_188 = None
                                                                            try:
                                                                                value_190 = local_t2p_l12469_b66cd31062_0.get()
                                                                                if value_190 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_191 = value_190.get()
                                                                                value_189 = value_191
                                                                            except PortableFault as value_192:
                                                                                value_188 = value_192
                                                                                value_189 = None
                                                                            value_193 = local_t2p_l12475_72eca26849_23
                                                                            value_194 = value_193 - 240.0
                                                                            if value_188 is not None:
                                                                                raise value_188
                                                                            value_189._cell(0).value = value_194
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_195 = None
                                                                            try:
                                                                                value_197 = local_t2p_l12469_b66cd31062_0.get()
                                                                                if value_197 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_198 = value_197.get()
                                                                                value_196 = value_198
                                                                            except PortableFault as value_199:
                                                                                value_195 = value_199
                                                                                value_196 = None
                                                                            if value_195 is not None:
                                                                                raise value_195
                                                                            value_196._cell(1).value = 3.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_200 = None
                                                                            try:
                                                                                value_202 = local_t2p_l12469_b66cd31062_0.get()
                                                                                _stmt_stack[-1].append(value_202)
                                                                                if value_202 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_203 = value_202.get()
                                                                                _stmt_stack[-1].append(value_203)
                                                                                value_201 = value_203
                                                                            except PortableFault as value_204:
                                                                                value_200 = value_204
                                                                                value_201 = None
                                                                            value_205 = local_t2p_l12475_72eca26849_23
                                                                            value_206 = value_205 == 240.0
                                                                            if value_206:
                                                                                value_207 = 144.0
                                                                            else:
                                                                                value_207 = 128.0
                                                                            if value_200 is not None:
                                                                                raise value_200
                                                                            value_201._cell(2).value = value_207
                                                                        with _roots.heap.statement_context:
                                                                            value_208 = None
                                                                            try:
                                                                                value_210 = local_t2p_l12469_b66cd31062_0.get()
                                                                                _stmt_stack[-1].append(value_210)
                                                                                if value_210 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_211 = value_210.get()
                                                                                _stmt_stack[-1].append(value_211)
                                                                                value_209 = value_211
                                                                            except PortableFault as value_212:
                                                                                value_208 = value_212
                                                                                value_209 = None
                                                                            value_213 = local_t2p_l12475_72eca26849_23
                                                                            value_214 = value_213 == 244.0
                                                                            if value_214:
                                                                                value_215 = 143.0
                                                                            else:
                                                                                value_215 = 191.0
                                                                            if value_208 is not None:
                                                                                raise value_208
                                                                            value_209._cell(3).value = value_215
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_216 = local_t2p_l12473_431d2b6b9a_7.get()
                                                                            _stmt_stack[-1].append(value_216)
                                                                            if value_216 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_217 = value_216.get()
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = value_217.capacity
                                                                            try:
                                                                                value_217.cells.append(_Cell(65533.0))
                                                                                value_219 = len(value_217.cells)
                                                                                value_217.capacity = value_218 if value_219 <= value_218 else max(value_219, max(1, value_218 * 2))
                                                                                if value_217.capacity != value_218:
                                                                                    value_217.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                            value_132()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_220 = local_t2p_l12474_99fd57cf00_8
                                value_221 = value_220 + 1.0
                                local_t2p_l12474_99fd57cf00_8 = value_221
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
                value_222 = local_t2p_l12471_0d5d03b801_2.get()
                value_223 = value_222
                if value_222:
                    value_224 = local_t2p_l12469_b66cd31062_0.get()
                    _stmt_stack[-1].append(value_224)
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224.get()
                    _stmt_stack[-1].append(value_225)
                    value_226 = (value_225._fields[1].get() if value_225._addressed & (1 << 1) else value_225._fields[1])
                    value_227 = value_226 != 0.0
                    value_223 = value_227
                if value_223:
                    _stmt_stack.append([])
                    try:
                        value_228 = local_t2p_l12473_431d2b6b9a_7.get()
                        _stmt_stack[-1].append(value_228)
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = value_229.capacity
                        try:
                            value_229.cells.append(_Cell(65533.0))
                            value_231 = len(value_229.cells)
                            value_229.capacity = value_230 if value_231 <= value_230 else max(value_231, max(1, value_230 * 2))
                            if value_229.capacity != value_230:
                                value_229.owner = object()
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
                        value_232 = None
                        try:
                            value_234 = local_t2p_l12469_b66cd31062_0.get()
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            value_233 = value_235
                        except PortableFault as value_236:
                            value_232 = value_236
                            value_233 = None
                        if value_232 is not None:
                            raise value_232
                        value_233._cell(1).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_237 = None
                        try:
                            value_239 = local_t2p_l12469_b66cd31062_0.get()
                            if value_239 is None:
                                raise PortableFault(1, None)
                            value_240 = value_239.get()
                            value_238 = value_240
                        except PortableFault as value_241:
                            value_237 = value_241
                            value_238 = None
                        if value_237 is not None:
                            raise value_237
                        value_238._cell(0).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_242 = None
                        try:
                            value_244 = local_t2p_l12469_b66cd31062_0.get()
                            if value_244 is None:
                                raise PortableFault(1, None)
                            value_245 = value_244.get()
                            value_243 = value_245
                        except PortableFault as value_246:
                            value_242 = value_246
                            value_243 = None
                        if value_242 is not None:
                            raise value_242
                        value_243._cell(2).value = 128.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_247 = None
                        try:
                            value_249 = local_t2p_l12469_b66cd31062_0.get()
                            if value_249 is None:
                                raise PortableFault(1, None)
                            value_250 = value_249.get()
                            value_248 = value_250
                        except PortableFault as value_251:
                            value_247 = value_251
                            value_248 = None
                        if value_247 is not None:
                            raise value_247
                        value_248._cell(3).value = 191.0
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
                value_252 = local_t2p_l12473_431d2b6b9a_7.get()
                _stmt_stack[-1].append(value_252)
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252.get()
                _stmt_stack[-1].append(value_253)
                value_254 = 0.0
                if math.isnan(value_254):
                    value_254 = 0
                elif math.isinf(value_254):
                    value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                else:
                    value_254 = int(value_254)
                value_255 = int(value_254) & ((1 << 64) - 1)
                value_256 = local_t2p_l12473_431d2b6b9a_7.get()
                _stmt_stack[-1].append(value_256)
                if value_256 is None:
                    raise PortableFault(1, None)
                value_257 = value_256.get()
                _stmt_stack[-1].append(value_257)
                value_258 = len(value_257.cells)
                value_259 = int(value_258) & ((1 << 64) - 1)
                value_260 = float(value_259)
                value_261 = value_260
                if math.isnan(value_261):
                    value_261 = 0
                elif math.isinf(value_261):
                    value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                else:
                    value_261 = int(value_261)
                value_262 = int(value_261) & ((1 << 64) - 1)
                if value_255 < 0 or value_262 < value_255 or value_262 > len(value_253.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_263 = _roots.keep(bytearray())
                for value_264 in range(value_255, value_262):
                    value_265 = _roots.keep(value_253.cells[value_264].get())
                    if not (0 <= value_265 <= 65535) or int(value_265) != value_265:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_266 = int(value_265)
                    value_263.append(value_266 & 255)
                    value_263.append(value_266 >> 8)
                try:
                    value_267 = value_263.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_267
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_utf8_ts_t2p_inert_static_bootstra_82690f7260(state) -> None:
    "Generated function: fn_t2p_rt_utf8_ts_t2p_inert_static_bootstra_82690f7260"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
