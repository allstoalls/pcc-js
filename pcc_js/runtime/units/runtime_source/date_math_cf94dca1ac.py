# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663634363137343635356636643631373436383566373437335f7334343631373436353436363936353663363437333566333133363339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_year_4cb4ea2558(self):
        return self._cell(0)

    @property
    def _slot_month_a5c7d1719e(self):
        return self._cell(1)

    @property
    def _slot_date_0e87632cd4(self):
        return self._cell(2)

    @property
    def _slot_weekday_82d048d26e(self):
        return self._cell(3)

    @property
    def _slot_hour_9ac0add475(self):
        return self._cell(4)

    @property
    def _slot_minute_28cdd20eaf(self):
        return self._cell(5)

    @property
    def _slot_second_16367aacb6(self):
        return self._cell(6)

    @property
    def _slot_millisecond_e43b269461(self):
        return self._cell(7)

def fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, local_t2p_l14774_aac882e38d_0) -> bool:
    "Generated function: fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14774_aac882e38d_0.get()
            value_3 = local_t2p_l14774_aac882e38d_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l14774_aac882e38d_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l14774_aac882e38d_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            _leaf_result = value_9
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14774_aac882e38d_0, _leaf_result))

_linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7 = False
def fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, local_t2p_l14775_6393b576db_0) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7"
    global _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7 = True
    with state._heap.frame(state, (local_t2p_l14775_6393b576db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14775_6393b576db_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l14775_6393b576db_0.get()
                    value_8 = -(8640000000000000.0)
                    value_9 = value_7 < value_8
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l14775_6393b576db_0.get()
                        value_12 = value_11 > 8640000000000000.0
                        value_10 = value_12
                    value_6 = value_10
                if value_6:
                    try:
                        if 0.0 == 0.0:
                            value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = 0.0 / 0.0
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
                value_14 = local_t2p_l14775_6393b576db_0.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_15)
                local_t2p_l14776_b76f83c7d5_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l14776_b76f83c7d5_16
                value_19 = value_18 == 0.0
                if value_19:
                    value_20 = 0.0
                else:
                    value_21 = local_t2p_l14776_b76f83c7d5_16
                    value_20 = value_21
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, local_t2p_l14777_2598c1e9f0_0, local_t2p_l14778_ef531e1f04_1) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148"
    with state._heap.frame(state, (local_t2p_l14777_2598c1e9f0_0, local_t2p_l14778_ef531e1f04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l14777_2598c1e9f0_0.get()
                value_4 = local_t2p_l14778_ef531e1f04_1.get()
                if value_4 == 0.0:
                    value_5 = float('nan')
                else:
                    try:
                        value_5 = math.fmod(value_3, value_4)
                    except ValueError:
                        value_5 = float('nan')
                local_t2p_l14779_e6d1050bfb_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l14779_e6d1050bfb_5
                value_8 = value_7 < 0.0
                if value_8:
                    value_10 = local_t2p_l14779_e6d1050bfb_5
                    value_11 = local_t2p_l14778_ef531e1f04_1.get()
                    value_12 = value_10 + value_11
                    value_9 = value_12
                else:
                    value_13 = local_t2p_l14779_e6d1050bfb_5
                    value_14 = value_13 == 0.0
                    if value_14:
                        value_15 = 0.0
                    else:
                        value_16 = local_t2p_l14779_e6d1050bfb_5
                        value_15 = value_16
                    value_9 = value_15
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, local_t2p_l14780_b4758cbcd5_0) -> bool:
    "Generated function: fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14780_b4758cbcd5_0.get()
            if 4.0 == 0.0:
                value_3 = float('nan')
            else:
                try:
                    value_3 = math.fmod(value_2, 4.0)
                except ValueError:
                    value_3 = float('nan')
            value_4 = value_3 == 0.0
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l14780_b4758cbcd5_0.get()
                if 100.0 == 0.0:
                    value_7 = float('nan')
                else:
                    try:
                        value_7 = math.fmod(value_6, 100.0)
                    except ValueError:
                        value_7 = float('nan')
                value_8 = value_7 != 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l14780_b4758cbcd5_0.get()
                    if 400.0 == 0.0:
                        value_11 = float('nan')
                    else:
                        try:
                            value_11 = math.fmod(value_10, 400.0)
                        except ValueError:
                            value_11 = float('nan')
                    value_12 = value_11 == 0.0
                    value_9 = value_12
                value_5 = value_9
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14780_b4758cbcd5_0, _leaf_result))

_linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb = False
def fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, local_t2p_l14781_88b0aca979_0) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb"
    global _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb = True
    with state._heap.frame(state, (local_t2p_l14781_88b0aca979_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14781_88b0aca979_0.get()
                value_3 = value_2 - 1970.0
                value_4 = 365.0 * value_3
                value_5 = local_t2p_l14781_88b0aca979_0.get()
                value_6 = value_5 - 1969.0
                if 4.0 == 0.0:
                    value_7 = float('nan') if value_6 == 0.0 or math.isnan(value_6) else math.copysign(float('inf'), value_6 * math.copysign(1.0, 4.0))
                else:
                    value_7 = value_6 / 4.0
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_8)
                value_10 = value_4 + value_9
                value_11 = local_t2p_l14781_88b0aca979_0.get()
                value_12 = value_11 - 1901.0
                if 100.0 == 0.0:
                    value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 100.0))
                else:
                    value_13 = value_12 / 100.0
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_14)
                value_16 = value_10 - value_15
                value_17 = local_t2p_l14781_88b0aca979_0.get()
                value_18 = value_17 - 1601.0
                if 400.0 == 0.0:
                    value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 400.0))
                else:
                    value_19 = value_18 / 400.0
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_20)
                value_22 = value_16 + value_21
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, local_t2p_l14782_c2c348bd34_0, local_t2p_l14783_98cb52e8b8_1) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa"
    with state._heap.frame(state, (local_t2p_l14782_c2c348bd34_0, local_t2p_l14783_98cb52e8b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l14783_98cb52e8b8_1.get()
                value_6 = value_5
                if math.isnan(value_6):
                    value_6 = 0
                elif math.isinf(value_6):
                    value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
                else:
                    value_6 = int(value_6)
                value_7 = int(value_6) & ((1 << 64) - 1)
                if value_7 < 0 or value_7 >= len(value_4.cells):
                    raise PortableFault(1, None)
                value_8 = value_4.cells[value_7].get()
                value_9 = local_t2p_l14783_98cb52e8b8_1.get()
                value_10 = value_9 >= 2.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14782_c2c348bd34_0.get()
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_13)
                    value_11 = value_14
                if value_11:
                    value_15 = 1.0
                else:
                    value_15 = 0.0
                value_16 = value_8 + value_15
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

_linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5 = False
def fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, local_t2p_l14784_ad6ba0bab5_0):
    "Generated function: fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5"
    global _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5 = True
    with state._heap.frame(state, (local_t2p_l14784_ad6ba0bab5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14784_ad6ba0bab5_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l14784_ad6ba0bab5_0.get()
                    value_8 = -(8640000086400000.0)
                    value_9 = value_7 < value_8
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l14784_ad6ba0bab5_0.get()
                        value_12 = value_11 > 8640000086400000.0
                        value_10 = value_12
                    value_6 = value_10
                if value_6:
                    try:
                        if 0.0 == 0.0:
                            value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = 0.0 / 0.0
                        local_t2p_l14785_413a997ed6_13 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = local_t2p_l14785_413a997ed6_13
                                value_16 = local_t2p_l14785_413a997ed6_13
                                value_17 = local_t2p_l14785_413a997ed6_13
                                value_18 = local_t2p_l14785_413a997ed6_13
                                value_19 = local_t2p_l14785_413a997ed6_13
                                value_20 = local_t2p_l14785_413a997ed6_13
                                value_21 = local_t2p_l14785_413a997ed6_13
                                value_22 = local_t2p_l14785_413a997ed6_13
                                value_23 = Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22)
                                local_t2p_l14786_9c8b6c254e_23 = _roots.bind(_Cell(value_23))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = _roots.keep(local_t2p_l14786_9c8b6c254e_23)
                            value_26 = value_25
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
                value_27 = local_t2p_l14784_ad6ba0bab5_0.get()
                if 86400000.0 == 0.0:
                    value_28 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, 86400000.0))
                else:
                    value_28 = value_27 / 86400000.0
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_29)
                local_t2p_l14787_7a4826b9c8_30 = value_30
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = -(271823.0)
                local_t2p_l14788_cf7a82e2ed_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14789_77b0b817aa_33 = 275762.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_35 = local_t2p_l14788_cf7a82e2ed_32
                        value_36 = value_35 + 1.0
                        value_37 = local_t2p_l14789_77b0b817aa_33
                        value_38 = value_36 < value_37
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
                            value_40 = local_t2p_l14788_cf7a82e2ed_32
                            value_41 = local_t2p_l14789_77b0b817aa_33
                            value_42 = value_40 + value_41
                            if 2.0 == 0.0:
                                value_43 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, 2.0))
                            else:
                                value_43 = value_42 / 2.0
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_44)
                            local_t2p_l14790_7cc43c6add_45 = value_45
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l14790_7cc43c6add_45
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_48)
                            value_50 = local_t2p_l14787_7a4826b9c8_30
                            value_51 = value_49 <= value_50
                            if value_51:
                                try:
                                    value_52 = local_t2p_l14790_7cc43c6add_45
                                    local_t2p_l14788_cf7a82e2ed_32 = value_52
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_53 = local_t2p_l14790_7cc43c6add_45
                                    local_t2p_l14789_77b0b817aa_33 = value_53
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
                value_54 = local_t2p_l14787_7a4826b9c8_30
                value_55 = local_t2p_l14788_cf7a82e2ed_32
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_56)
                value_58 = value_54 - value_57
                local_t2p_l14791_00ceb3b84d_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14792_46e313f237_59 = 0.0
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
                        value_61 = local_t2p_l14792_46e313f237_59
                        value_62 = value_61 < 11.0
                        value_63 = value_62
                        if value_62:
                            value_64 = local_t2p_l14791_00ceb3b84d_58
                            value_65 = local_t2p_l14788_cf7a82e2ed_32
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l14792_46e313f237_59
                            value_68 = value_67 + 1.0
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_66, value_69)
                            value_71 = value_64 >= value_70
                            value_63 = value_71
                        value_72 = value_63
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_72:
                        break
                    try:
                        try:
                            value_73 = local_t2p_l14792_46e313f237_59
                            value_74 = value_73 + 1.0
                            local_t2p_l14792_46e313f237_59 = value_74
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
                value_75 = local_t2p_l14784_ad6ba0bab5_0.get()
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(86400000.0)
                _stmt_stack[-1].append(value_77)
                value_78 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_76, value_77)
                local_t2p_l14793_9c8f1a6285_78 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_80 = local_t2p_l14788_cf7a82e2ed_32
                        value_81 = local_t2p_l14792_46e313f237_59
                        value_82 = local_t2p_l14791_00ceb3b84d_58
                        value_83 = local_t2p_l14788_cf7a82e2ed_32
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l14792_46e313f237_59
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_84, value_86)
                        value_88 = value_82 - value_87
                        value_89 = value_88 + 1.0
                        value_90 = local_t2p_l14787_7a4826b9c8_30
                        value_91 = value_90 + 4.0
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(7.0)
                        _stmt_stack[-1].append(value_93)
                        value_94 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_92, value_93)
                        value_95 = local_t2p_l14793_9c8f1a6285_78
                        if 3600000.0 == 0.0:
                            value_96 = float('nan') if value_95 == 0.0 or math.isnan(value_95) else math.copysign(float('inf'), value_95 * math.copysign(1.0, 3600000.0))
                        else:
                            value_96 = value_95 / 3600000.0
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_97)
                        value_99 = local_t2p_l14793_9c8f1a6285_78
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(3600000.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_100, value_101)
                        if 60000.0 == 0.0:
                            value_103 = float('nan') if value_102 == 0.0 or math.isnan(value_102) else math.copysign(float('inf'), value_102 * math.copysign(1.0, 60000.0))
                        else:
                            value_103 = value_102 / 60000.0
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_104)
                        value_106 = local_t2p_l14793_9c8f1a6285_78
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(60000.0)
                        _stmt_stack[-1].append(value_108)
                        value_109 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_107, value_108)
                        if 1000.0 == 0.0:
                            value_110 = float('nan') if value_109 == 0.0 or math.isnan(value_109) else math.copysign(float('inf'), value_109 * math.copysign(1.0, 1000.0))
                        else:
                            value_110 = value_109 / 1000.0
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_111)
                        value_113 = local_t2p_l14793_9c8f1a6285_78
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(1000.0)
                        _stmt_stack[-1].append(value_115)
                        value_116 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_114, value_115)
                        value_117 = _roots.keep(Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(value_80, value_81, value_89, value_94, value_98, value_105, value_112, value_116))
                        local_t2p_l14794_1d543f050c_117 = _roots.bind(_Cell(value_117))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_119 = _roots.keep(local_t2p_l14794_1d543f050c_117)
                    value_120 = value_119
                _roots.operands[0].append(value_120)
                return value_120
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686 = False
def fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, local_t2p_l14795_ba4aaeee5e_0, local_t2p_l14796_889e9c3cd7_1, local_t2p_l14797_83dd7637e3_2) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686"
    global _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686 = True
    with state._heap.frame(state, (local_t2p_l14795_ba4aaeee5e_0, local_t2p_l14796_889e9c3cd7_1, local_t2p_l14797_83dd7637e3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14795_ba4aaeee5e_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l14796_889e9c3cd7_1.get()
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_10)
                    value_12 = not (value_11)
                    value_8 = value_12
                value_13 = value_8
                if not value_8:
                    value_14 = local_t2p_l14797_83dd7637e3_2.get()
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_15)
                    value_17 = not (value_16)
                    value_13 = value_17
                if value_13:
                    try:
                        if 0.0 == 0.0:
                            value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_18 = 0.0 / 0.0
                        return value_18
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
                value_19 = local_t2p_l14795_ba4aaeee5e_0.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_20)
                value_22 = local_t2p_l14796_889e9c3cd7_1.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_23)
                if 12.0 == 0.0:
                    value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 12.0))
                else:
                    value_25 = value_24 / 12.0
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_26)
                value_28 = value_21 + value_27
                local_t2p_l14798_dbc7a9374e_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l14796_889e9c3cd7_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(12.0)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_33, value_34)
                local_t2p_l14799_31ec93191f_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l14798_dbc7a9374e_28
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_38)
                value_40 = local_t2p_l14798_dbc7a9374e_28
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l14799_31ec93191f_35
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_41, value_43)
                value_45 = value_39 + value_44
                value_46 = local_t2p_l14797_83dd7637e3_2.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_47)
                value_49 = value_45 + value_48
                value_50 = value_49 - 1.0
                return value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c = False
def fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, local_t2p_l14800_e00dc6708a_0, local_t2p_l14801_53e981b44f_1, local_t2p_l14802_198bd4a4d6_2, local_t2p_l14803_986aa5ff05_3) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c"
    global _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c = True
    with state._heap.frame(state, (local_t2p_l14800_e00dc6708a_0, local_t2p_l14801_53e981b44f_1, local_t2p_l14802_198bd4a4d6_2, local_t2p_l14803_986aa5ff05_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14800_e00dc6708a_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_6)
                value_8 = not (value_7)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l14801_53e981b44f_1.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_11)
                    value_13 = not (value_12)
                    value_9 = value_13
                value_14 = value_9
                if not value_9:
                    value_15 = local_t2p_l14802_198bd4a4d6_2.get()
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_16)
                    value_18 = not (value_17)
                    value_14 = value_18
                value_19 = value_14
                if not value_14:
                    value_20 = local_t2p_l14803_986aa5ff05_3.get()
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_21)
                    value_23 = not (value_22)
                    value_19 = value_23
                if value_19:
                    try:
                        if 0.0 == 0.0:
                            value_24 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_24 = 0.0 / 0.0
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
                value_25 = local_t2p_l14800_e00dc6708a_0.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_26)
                value_28 = value_27 * 3600000.0
                value_29 = local_t2p_l14801_53e981b44f_1.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_30)
                value_32 = value_31 * 60000.0
                value_33 = value_28 + value_32
                value_34 = local_t2p_l14802_198bd4a4d6_2.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_35)
                value_37 = value_36 * 1000.0
                value_38 = value_33 + value_37
                value_39 = local_t2p_l14803_986aa5ff05_3.get()
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_40)
                value_42 = value_38 + value_41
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

def fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43(state):
    "Generated function: fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in (0.0, 31.0, 59.0, 90.0, 120.0, 151.0, 181.0, 212.0, 243.0, 273.0, 304.0, 334.0,)]
                        value_2 = _Vector(value_1, 12)
                        local_t2p_l71414_e6ab1cdd94_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71414_e6ab1cdd94_2)
                    value_5 = value_4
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

def fn_t2p_rt_date_math_ts_t2p_u7432705f72745f6_ed68bba777(state):
    "Generated function: fn_t2p_rt_date_math_ts_t2p_u7432705f72745f6_ed68bba777"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43(state)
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
