# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323639363736393665373435663662363537323665363536633566373437335f73346436313637343436393736363937333639366636653566333733323331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_quotient_d861ee362e(self):
        return self._cell(0)

    @property
    def _slot_remainder_9fad7c5706(self):
        return self._cell(1)

class Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323639363736393665373435663662363537323665363536633566373437335f7334643631363735333664363136633663343436393736363937333639366636653566333733383337"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_quotient_d861ee362e(self):
        return self._cell(0)

    @property
    def _slot_remainder_9fad7c5706(self):
        return self._cell(1)

class Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323639363736393665373435663662363537323665363536633566373437335f7335333639363736653635363434643631363735663337333133383332"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_negative_09f04951af(self):
        return self._cell(0)

    @property
    def _slot_magnitude_cdcb99c240(self):
        return self._cell(1)

def fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, local_t2p_l660_4f8a1c8e3f_0):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb"
    with state._heap.frame(state, (local_t2p_l660_4f8a1c8e3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l661_e945fede9b_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l661_e945fede9b_2)
                    value_5 = value_4
                local_t2p_l662_a458eb8ed8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l663_97fcd78a94_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l663_97fcd78a94_6
                            value_9 = local_t2p_l660_4f8a1c8e3f_0.get()
                            value_10 = value_8 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l662_a458eb8ed8_5
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = value_13.capacity
                                try:
                                    value_13.cells.append(_Cell(0.0))
                                    value_15 = len(value_13.cells)
                                    value_13.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                                    if value_13.capacity != value_14:
                                        value_13.owner = object()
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
                                value_16 = local_t2p_l663_97fcd78a94_6
                                value_17 = value_16 + 1.0
                                local_t2p_l663_97fcd78a94_6 = value_17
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
                value_18 = local_t2p_l662_a458eb8ed8_5
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, local_t2p_l664_0e5f0726fa_0):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35"
    with state._heap.frame(state, (local_t2p_l664_0e5f0726fa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l664_0e5f0726fa_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                local_t2p_l665_f03452befc_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_8 = local_t2p_l665_f03452befc_6
                        value_9 = value_8 > 0.0
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l664_0e5f0726fa_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = local_t2p_l665_f03452befc_6
                            value_14 = value_13 - 1.0
                            value_15 = value_14
                            if math.isnan(value_15):
                                value_15 = 0
                            elif math.isinf(value_15):
                                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                            else:
                                value_15 = int(value_15)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            if value_16 < 0 or value_16 >= len(value_12.cells):
                                raise PortableFault(1, None)
                            value_17 = value_12.cells[value_16].get()
                            value_18 = value_17 == 0.0
                            value_10 = value_18
                        value_19 = value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_19:
                        break
                    try:
                        try:
                            value_20 = local_t2p_l665_f03452befc_6
                            value_21 = value_20 - 1.0
                            local_t2p_l665_f03452befc_6 = value_21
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
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l666_e16dd55cc3_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l666_e16dd55cc3_22)
                    value_25 = value_24
                local_t2p_l667_78a377b956_25 = value_25
                _roots.scopes[-1].append(local_t2p_l667_78a377b956_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l668_105b601752_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l668_105b601752_26
                            value_29 = local_t2p_l665_f03452befc_6
                            value_30 = value_28 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l667_78a377b956_25
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l664_0e5f0726fa_0.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l668_105b601752_26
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
                                value_40 = value_33.capacity
                                try:
                                    value_33.cells.append(_Cell(value_39))
                                    value_41 = len(value_33.cells)
                                    value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                    if value_33.capacity != value_40:
                                        value_33.owner = object()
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
                                value_42 = local_t2p_l668_105b601752_26
                                value_43 = value_42 + 1.0
                                local_t2p_l668_105b601752_26 = value_43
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
                value_44 = local_t2p_l667_78a377b956_25
                _roots.operands[0].append(value_44)
                return value_44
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

def fn_t2p_rt_bigint_kernel_ts_magIsZero_1219___f8499242f6(state, local_t2p_l669_b5eb9cb06d_0) -> bool:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magIsZero_1219___f8499242f6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l669_b5eb9cb06d_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = len(value_3.cells)
            value_5 = int(value_4) & ((1 << 64) - 1)
            value_6 = float(value_5)
            value_7 = value_6 == 0.0
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l669_b5eb9cb06d_0, _leaf_result))

def fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, local_t2p_l670_82db0306ec_0):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac"
    with state._heap.frame(state, (local_t2p_l670_82db0306ec_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l671_de96e09137_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l671_de96e09137_2)
                    value_5 = value_4
                local_t2p_l672_cebd02ed0f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l672_cebd02ed0f_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l670_82db0306ec_0.get()
                local_t2p_l673_c96414d41c_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_9 = local_t2p_l673_c96414d41c_7
                        value_10 = value_9 > 0.0
                        value_11 = value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_11:
                        break
                    try:
                        try:
                            value_12 = local_t2p_l673_c96414d41c_7
                            value_13 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                            if value_13 == 0.0:
                                value_14 = float('nan')
                            else:
                                try:
                                    value_14 = math.fmod(value_12, value_13)
                                except ValueError:
                                    value_14 = float('nan')
                            local_t2p_l674_d1ce2788bf_14 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l672_cebd02ed0f_5
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l674_d1ce2788bf_14
                            value_19 = value_17.capacity
                            try:
                                value_17.cells.append(_Cell(value_18))
                                value_20 = len(value_17.cells)
                                value_17.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                                if value_17.capacity != value_19:
                                    value_17.owner = object()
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
                            value_21 = local_t2p_l673_c96414d41c_7
                            value_22 = local_t2p_l674_d1ce2788bf_14
                            value_23 = value_21 - value_22
                            value_24 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                            if value_24 == 0.0:
                                value_25 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, value_24))
                            else:
                                value_25 = value_23 / value_24
                            local_t2p_l673_c96414d41c_7 = value_25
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
                value_26 = local_t2p_l672_cebd02ed0f_5
                _roots.operands[0].append(value_26)
                return value_26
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

def fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc"
    with state._heap.frame(state, (local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l678_6c87c6a3ff_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l678_6c87c6a3ff_4)
                    value_7 = value_6
                local_t2p_l679_59386d15de_7 = value_7
                _roots.scopes[-1].append(local_t2p_l679_59386d15de_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l677_94601467aa_2.get()
                local_t2p_l680_60d4bff0cf_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l681_68a5fc9c41_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l681_68a5fc9c41_10
                            value_13 = local_t2p_l675_4094721b58_0.get()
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
                            try:
                                value_20 = local_t2p_l675_4094721b58_0.get()
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = local_t2p_l681_68a5fc9c41_10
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
                                value_26 = local_t2p_l676_0cbaeab165_1.get()
                                value_27 = value_25 * value_26
                                value_28 = local_t2p_l680_60d4bff0cf_9
                                value_29 = value_27 + value_28
                                local_t2p_l682_ba80ab6d2f_29 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_31 = local_t2p_l682_ba80ab6d2f_29
                                value_32 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                if value_32 == 0.0:
                                    value_33 = float('nan')
                                else:
                                    try:
                                        value_33 = math.fmod(value_31, value_32)
                                    except ValueError:
                                        value_33 = float('nan')
                                local_t2p_l683_80b808841d_33 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l679_59386d15de_7
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l683_80b808841d_33
                                value_38 = value_36.capacity
                                try:
                                    value_36.cells.append(_Cell(value_37))
                                    value_39 = len(value_36.cells)
                                    value_36.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                                    if value_36.capacity != value_38:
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
                            try:
                                value_40 = local_t2p_l682_ba80ab6d2f_29
                                value_41 = local_t2p_l683_80b808841d_33
                                value_42 = value_40 - value_41
                                value_43 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                if value_43 == 0.0:
                                    value_44 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, value_43))
                                else:
                                    value_44 = value_42 / value_43
                                local_t2p_l680_60d4bff0cf_9 = value_44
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
                                value_45 = local_t2p_l681_68a5fc9c41_10
                                value_46 = value_45 + 1.0
                                local_t2p_l681_68a5fc9c41_10 = value_46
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
                while True:
                    try:
                        value_47 = local_t2p_l680_60d4bff0cf_9
                        value_48 = value_47 > 0.0
                        value_49 = value_48
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_49:
                        break
                    try:
                        try:
                            value_50 = local_t2p_l680_60d4bff0cf_9
                            value_51 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                            if value_51 == 0.0:
                                value_52 = float('nan')
                            else:
                                try:
                                    value_52 = math.fmod(value_50, value_51)
                                except ValueError:
                                    value_52 = float('nan')
                            local_t2p_l684_6b13b4dad6_52 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l679_59386d15de_7
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l684_6b13b4dad6_52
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
                        try:
                            value_59 = local_t2p_l680_60d4bff0cf_9
                            value_60 = local_t2p_l684_6b13b4dad6_52
                            value_61 = value_59 - value_60
                            value_62 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                            if value_62 == 0.0:
                                value_63 = float('nan') if value_61 == 0.0 or math.isnan(value_61) else math.copysign(float('inf'), value_61 * math.copysign(1.0, value_62))
                            else:
                                value_63 = value_61 / value_62
                            local_t2p_l680_60d4bff0cf_9 = value_63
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
                value_64 = local_t2p_l679_59386d15de_7
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_65)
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

def fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27"
    with state._heap.frame(state, (local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l685_bed57af6b0_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l687_bc56bf406b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l687_bc56bf406b_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l688_493fa9e565_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_12 = local_t2p_l685_bed57af6b0_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_14 = len(value_13.cells)
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    value_16 = float(value_15)
                    value_17 = value_16 - 1.0
                    local_t2p_l689_b1b645e8d3_17 = value_17
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l689_b1b645e8d3_17
                            value_20 = value_19 >= 0.0
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l688_493fa9e565_10
                                value_23 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                value_24 = value_22 * value_23
                                value_25 = local_t2p_l685_bed57af6b0_0.get()
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l689_b1b645e8d3_17
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                value_31 = value_24 + value_30
                                local_t2p_l690_e5fb00f723_31 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_33 = local_t2p_l690_e5fb00f723_31
                                value_34 = local_t2p_l686_92366ffb5a_1.get()
                                if value_34 == 0.0:
                                    value_35 = float('nan')
                                else:
                                    try:
                                        value_35 = math.fmod(value_33, value_34)
                                    except ValueError:
                                        value_35 = float('nan')
                                local_t2p_l688_493fa9e565_10 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_36 = None
                                try:
                                    value_38 = local_t2p_l687_bc56bf406b_9
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_37 = value_39
                                except PortableFault as value_40:
                                    value_36 = value_40
                                    value_37 = None
                                value_41 = local_t2p_l689_b1b645e8d3_17
                                value_42 = value_41
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                value_44 = local_t2p_l690_e5fb00f723_31
                                value_45 = local_t2p_l688_493fa9e565_10
                                value_46 = value_44 - value_45
                                value_47 = local_t2p_l686_92366ffb5a_1.get()
                                if value_47 == 0.0:
                                    value_48 = float('nan') if value_46 == 0.0 or math.isnan(value_46) else math.copysign(float('inf'), value_46 * math.copysign(1.0, value_47))
                                else:
                                    value_48 = value_46 / value_47
                                if value_36 is not None:
                                    raise value_36
                                if value_43 < 0 or value_43 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_37.cells[value_43].value = value_48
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
                                value_49 = local_t2p_l689_b1b645e8d3_17
                                value_50 = value_49 - 1.0
                                local_t2p_l689_b1b645e8d3_17 = value_50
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
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l687_bc56bf406b_9
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l688_493fa9e565_10
                        value_55 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(value_53, value_54))
                        local_t2p_l691_23161ab220_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l691_23161ab220_55)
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

def fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891"
    with state._heap.frame(state, (local_t2p_l692_134db50d7d_0, local_t2p_l693_291882e2f9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l694_4663863b8a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l694_4663863b8a_3)
                    value_6 = value_5
                local_t2p_l695_c036deef79_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l692_134db50d7d_0.get()
                local_t2p_l696_cdc11a75b6_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l693_291882e2f9_1.get()
                local_t2p_l697_7c5a81d2ed_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l698_842daee19c_11 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_13 = local_t2p_l697_7c5a81d2ed_10
                        value_14 = local_t2p_l693_291882e2f9_1.get()
                        value_15 = value_13 * value_14
                        value_16 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                        value_17 = value_15 < value_16
                        value_18 = value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_18:
                        break
                    try:
                        try:
                            value_19 = local_t2p_l697_7c5a81d2ed_10
                            value_20 = local_t2p_l693_291882e2f9_1.get()
                            value_21 = value_19 * value_20
                            local_t2p_l697_7c5a81d2ed_10 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_22 = local_t2p_l698_842daee19c_11
                            value_23 = value_22 + 1.0
                            local_t2p_l698_842daee19c_11 = value_23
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
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_24 = local_t2p_l696_cdc11a75b6_8.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = len(value_25.cells)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        value_28 = float(value_27)
                        value_29 = value_28 > 0.0
                        value_30 = value_29
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_30:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l696_cdc11a75b6_8.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l697_7c5a81d2ed_10
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l699_7be156771c_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l699_7be156771c_35)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = local_t2p_l699_7be156771c_35
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                local_t2p_l696_cdc11a75b6_8.value = value_39
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_40 = local_t2p_l699_7be156771c_35
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                local_t2p_l700_7aaa304b72_42 = value_42
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l701_5f794eb7c4_43 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_45 = local_t2p_l701_5f794eb7c4_43
                                            value_46 = local_t2p_l698_842daee19c_11
                                            value_47 = value_45 < value_46
                                            value_48 = value_47
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_48:
                                            break
                                        try:
                                            def value_49():
                                                nonlocal local_t2p_l697_7c5a81d2ed_10, local_t2p_l698_842daee19c_11, local_t2p_l700_7aaa304b72_42, local_t2p_l701_5f794eb7c4_43
                                                with _roots.heap.statement_context:
                                                    value_50 = local_t2p_l696_cdc11a75b6_8.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = len(value_51.cells)
                                                    value_53 = int(value_52) & ((1 << 64) - 1)
                                                    value_54 = float(value_53)
                                                    value_55 = value_54 == 0.0
                                                    value_56 = value_55
                                                    if value_55:
                                                        value_57 = local_t2p_l700_7aaa304b72_42
                                                        value_58 = value_57 == 0.0
                                                        value_56 = value_58
                                                    value_59 = value_56
                                                    if value_56:
                                                        value_60 = local_t2p_l701_5f794eb7c4_43
                                                        value_61 = value_60 > 0.0
                                                        value_59 = value_61
                                                    if value_59:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                try:
                                                    value_62 = local_t2p_l700_7aaa304b72_42
                                                    value_63 = local_t2p_l693_291882e2f9_1.get()
                                                    if value_63 == 0.0:
                                                        value_64 = float('nan')
                                                    else:
                                                        try:
                                                            value_64 = math.fmod(value_62, value_63)
                                                        except ValueError:
                                                            value_64 = float('nan')
                                                    local_t2p_l702_aeca9e656a_64 = value_64
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_66 = local_t2p_l695_c036deef79_6.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    if value_66 is None:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66.get()
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = local_t2p_l702_aeca9e656a_64
                                                    value_69 = value_67.capacity
                                                    try:
                                                        value_67.cells.append(_Cell(value_68))
                                                        value_70 = len(value_67.cells)
                                                        value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                                        if value_67.capacity != value_69:
                                                            value_67.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_71 = local_t2p_l700_7aaa304b72_42
                                                    value_72 = local_t2p_l702_aeca9e656a_64
                                                    value_73 = value_71 - value_72
                                                    value_74 = local_t2p_l693_291882e2f9_1.get()
                                                    if value_74 == 0.0:
                                                        value_75 = float('nan') if value_73 == 0.0 or math.isnan(value_73) else math.copysign(float('inf'), value_73 * math.copysign(1.0, value_74))
                                                    else:
                                                        value_75 = value_73 / value_74
                                                    local_t2p_l700_7aaa304b72_42 = value_75
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_49()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_76():
                                                nonlocal local_t2p_l697_7c5a81d2ed_10, local_t2p_l698_842daee19c_11, local_t2p_l700_7aaa304b72_42, local_t2p_l701_5f794eb7c4_43
                                                try:
                                                    value_77 = local_t2p_l701_5f794eb7c4_43
                                                    value_78 = value_77 + 1.0
                                                    local_t2p_l701_5f794eb7c4_43 = value_78
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_76()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
                with _roots.heap.scope_context:
                    try:
                        value_79 = _Vector([], 0)
                        local_t2p_l703_80f3c30de0_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l703_80f3c30de0_79)
                    value_82 = value_81
                local_t2p_l704_98633b8250_82 = value_82
                _roots.scopes[-1].append(local_t2p_l704_98633b8250_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l695_c036deef79_6.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                value_86 = len(value_85.cells)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = float(value_87)
                value_89 = value_88 - 1.0
                local_t2p_l705_e7f5534963_89 = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_91 = local_t2p_l705_e7f5534963_89
                        value_92 = value_91 > 0.0
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l695_c036deef79_6.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = local_t2p_l705_e7f5534963_89
                            value_97 = value_96
                            if math.isnan(value_97):
                                value_97 = 0
                            elif math.isinf(value_97):
                                value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                            else:
                                value_97 = int(value_97)
                            value_98 = int(value_97) & ((1 << 64) - 1)
                            if value_98 < 0 or value_98 >= len(value_95.cells):
                                raise PortableFault(1, None)
                            value_99 = value_95.cells[value_98].get()
                            value_100 = value_99 == 0.0
                            value_93 = value_100
                        value_101 = value_93
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_101:
                        break
                    try:
                        try:
                            value_102 = local_t2p_l705_e7f5534963_89
                            value_103 = value_102 - 1.0
                            local_t2p_l705_e7f5534963_89 = value_103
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
                value_104 = local_t2p_l695_c036deef79_6.get()
                _stmt_stack[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                value_106 = len(value_105.cells)
                value_107 = int(value_106) & ((1 << 64) - 1)
                value_108 = float(value_107)
                value_109 = value_108 == 0.0
                if value_109:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l704_98633b8250_82
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = value_111.capacity
                        try:
                            value_111.cells.append(_Cell(0.0))
                            value_113 = len(value_111.cells)
                            value_111.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                            if value_111.capacity != value_112:
                                value_111.owner = object()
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
                try:
                    value_114 = local_t2p_l705_e7f5534963_89
                    local_t2p_l706_09657225a7_114 = value_114
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_116 = local_t2p_l706_09657225a7_114
                            value_117 = value_116 >= 0.0
                            value_118 = value_117
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_118:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l704_98633b8250_82
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l695_c036deef79_6.get()
                                _stmt_stack[-1].append(value_121)
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l706_09657225a7_114
                                value_124 = value_123
                                if math.isnan(value_124):
                                    value_124 = 0
                                elif math.isinf(value_124):
                                    value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                else:
                                    value_124 = int(value_124)
                                value_125 = int(value_124) & ((1 << 64) - 1)
                                if value_125 < 0 or value_125 >= len(value_122.cells):
                                    raise PortableFault(1, None)
                                value_126 = value_122.cells[value_125].get()
                                value_127 = value_120.capacity
                                try:
                                    value_120.cells.append(_Cell(value_126))
                                    value_128 = len(value_120.cells)
                                    value_120.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                    if value_120.capacity != value_127:
                                        value_120.owner = object()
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
                                value_129 = local_t2p_l706_09657225a7_114
                                value_130 = value_129 - 1.0
                                local_t2p_l706_09657225a7_114 = value_130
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
                value_131 = local_t2p_l704_98633b8250_82
                _roots.operands[0].append(value_131)
                return value_131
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

def fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d"
    with state._heap.frame(state, (local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l707_808941561b_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l708_5e30f2c0b4_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 != value_12
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l707_808941561b_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = local_t2p_l708_5e30f2c0b4_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = len(value_20.cells)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        value_23 = float(value_22)
                        value_24 = value_18 < value_23
                        if value_24:
                            value_26 = -(1.0)
                            value_25 = value_26
                        else:
                            value_25 = 1.0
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
                try:
                    value_27 = local_t2p_l707_808941561b_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_29 = len(value_28.cells)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    value_31 = float(value_30)
                    value_32 = value_31 - 1.0
                    local_t2p_l709_b1faa52625_32 = value_32
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_34 = local_t2p_l709_b1faa52625_32
                            value_35 = value_34 >= 0.0
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l707_808941561b_0.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l709_b1faa52625_32
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = local_t2p_l708_5e30f2c0b4_1.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l709_b1faa52625_32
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
                                if value_49:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l707_808941561b_0.get()
                                        _stmt_stack[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l709_b1faa52625_32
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
                                        value_56 = local_t2p_l708_5e30f2c0b4_1.get()
                                        _stmt_stack[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l709_b1faa52625_32
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_57.cells[value_60].get()
                                        value_62 = value_55 < value_61
                                        if value_62:
                                            value_64 = -(1.0)
                                            value_63 = value_64
                                        else:
                                            value_63 = 1.0
                                        return value_63
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_65 = local_t2p_l709_b1faa52625_32
                                value_66 = value_65 - 1.0
                                local_t2p_l709_b1faa52625_32 = value_66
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
                return 0.0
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

def fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb"
    with state._heap.frame(state, (local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l710_4392852b6a_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l711_e6ca9a797e_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 > value_12
                if value_13:
                    value_15 = local_t2p_l710_4392852b6a_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_14 = value_19
                else:
                    value_20 = local_t2p_l711_e6ca9a797e_1.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_14 = value_24
                local_t2p_l712_bf83713cf2_24 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = _Vector([], 0)
                        local_t2p_l713_5ca124dbfe_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l713_5ca124dbfe_26)
                    value_29 = value_28
                local_t2p_l714_8cfc59fefb_29 = value_29
                _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_29)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l715_cfe8407563_30 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l716_627dc18c6e_31 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_33 = local_t2p_l716_627dc18c6e_31
                            value_34 = local_t2p_l712_bf83713cf2_24
                            value_35 = value_33 < value_34
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l716_627dc18c6e_31
                                value_38 = local_t2p_l710_4392852b6a_0.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = len(value_39.cells)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                value_42 = float(value_41)
                                value_43 = value_37 < value_42
                                if value_43:
                                    value_45 = local_t2p_l710_4392852b6a_0.get()
                                    _stmt_stack[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l716_627dc18c6e_31
                                    value_48 = value_47
                                    if math.isnan(value_48):
                                        value_48 = 0
                                    elif math.isinf(value_48):
                                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                    else:
                                        value_48 = int(value_48)
                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                    if value_49 < 0 or value_49 >= len(value_46.cells):
                                        raise PortableFault(1, None)
                                    value_50 = value_46.cells[value_49].get()
                                    value_44 = value_50
                                else:
                                    value_44 = 0.0
                                value_51 = local_t2p_l716_627dc18c6e_31
                                value_52 = local_t2p_l711_e6ca9a797e_1.get()
                                _stmt_stack[-1].append(value_52)
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = len(value_53.cells)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                value_56 = float(value_55)
                                value_57 = value_51 < value_56
                                if value_57:
                                    value_59 = local_t2p_l711_e6ca9a797e_1.get()
                                    _stmt_stack[-1].append(value_59)
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l716_627dc18c6e_31
                                    value_62 = value_61
                                    if math.isnan(value_62):
                                        value_62 = 0
                                    elif math.isinf(value_62):
                                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                    else:
                                        value_62 = int(value_62)
                                    value_63 = int(value_62) & ((1 << 64) - 1)
                                    if value_63 < 0 or value_63 >= len(value_60.cells):
                                        raise PortableFault(1, None)
                                    value_64 = value_60.cells[value_63].get()
                                    value_58 = value_64
                                else:
                                    value_58 = 0.0
                                value_65 = value_44 + value_58
                                value_66 = local_t2p_l715_cfe8407563_30
                                value_67 = value_65 + value_66
                                local_t2p_l717_52e2ccf3b4_67 = value_67
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l717_52e2ccf3b4_67
                                value_70 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                value_71 = value_69 >= value_70
                                if value_71:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l714_8cfc59fefb_29
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l717_52e2ccf3b4_67
                                        value_75 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                        value_76 = value_74 - value_75
                                        value_77 = value_73.capacity
                                        try:
                                            value_73.cells.append(_Cell(value_76))
                                            value_78 = len(value_73.cells)
                                            value_73.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                            if value_73.capacity != value_77:
                                                value_73.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l715_cfe8407563_30 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l714_8cfc59fefb_29
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l717_52e2ccf3b4_67
                                        value_82 = value_80.capacity
                                        try:
                                            value_80.cells.append(_Cell(value_81))
                                            value_83 = len(value_80.cells)
                                            value_80.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                            if value_80.capacity != value_82:
                                                value_80.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l715_cfe8407563_30 = 0.0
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
                            try:
                                value_84 = local_t2p_l716_627dc18c6e_31
                                value_85 = value_84 + 1.0
                                local_t2p_l716_627dc18c6e_31 = value_85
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
                value_86 = local_t2p_l715_cfe8407563_30
                value_87 = value_86 > 0.0
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l714_8cfc59fefb_29
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l715_cfe8407563_30
                        value_91 = value_89.capacity
                        try:
                            value_89.cells.append(_Cell(value_90))
                            value_92 = len(value_89.cells)
                            value_89.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                            if value_89.capacity != value_91:
                                value_89.owner = object()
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
            try:
                value_93 = local_t2p_l714_8cfc59fefb_29
                _roots.operands[0].append(value_93)
                return value_93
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

def fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2"
    with state._heap.frame(state, (local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l720_5eb1284116_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l720_5eb1284116_3)
                    value_6 = value_5
                local_t2p_l721_7cc20d5e03_6 = value_6
                _roots.scopes[-1].append(local_t2p_l721_7cc20d5e03_6)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l722_eadf510c11_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l723_b1605f31d7_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l723_b1605f31d7_8
                            value_11 = local_t2p_l718_7619bdef54_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l718_7619bdef54_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l723_b1605f31d7_8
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
                                value_24 = local_t2p_l723_b1605f31d7_8
                                value_25 = local_t2p_l719_923b901014_1.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = len(value_26.cells)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                value_29 = float(value_28)
                                value_30 = value_24 < value_29
                                if value_30:
                                    value_32 = local_t2p_l719_923b901014_1.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l723_b1605f31d7_8
                                    value_35 = value_34
                                    if math.isnan(value_35):
                                        value_35 = 0
                                    elif math.isinf(value_35):
                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                    else:
                                        value_35 = int(value_35)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                        raise PortableFault(1, None)
                                    value_37 = value_33.cells[value_36].get()
                                    value_31 = value_37
                                else:
                                    value_31 = 0.0
                                value_38 = value_23 - value_31
                                value_39 = local_t2p_l722_eadf510c11_7
                                value_40 = value_38 - value_39
                                local_t2p_l724_f6c3da6884_40 = value_40
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l724_f6c3da6884_40
                                value_43 = value_42 < 0.0
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l721_7cc20d5e03_6
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l724_f6c3da6884_40
                                        value_47 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                        value_48 = value_46 + value_47
                                        value_49 = value_45.capacity
                                        try:
                                            value_45.cells.append(_Cell(value_48))
                                            value_50 = len(value_45.cells)
                                            value_45.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                            if value_45.capacity != value_49:
                                                value_45.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l722_eadf510c11_7 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l721_7cc20d5e03_6
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l724_f6c3da6884_40
                                        value_54 = value_52.capacity
                                        try:
                                            value_52.cells.append(_Cell(value_53))
                                            value_55 = len(value_52.cells)
                                            value_52.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                            if value_52.capacity != value_54:
                                                value_52.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l722_eadf510c11_7 = 0.0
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
                            try:
                                value_56 = local_t2p_l723_b1605f31d7_8
                                value_57 = value_56 + 1.0
                                local_t2p_l723_b1605f31d7_8 = value_57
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
                value_58 = local_t2p_l721_7cc20d5e03_6
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_59)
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

def fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc(state, local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc"
    with state._heap.frame(state, (local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l725_4c74794d5e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l726_e7c44aaf9c_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = len(value_11.cells)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    value_14 = float(value_13)
                    value_15 = value_14 == 0.0
                    value_9 = value_15
                if value_9:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l727_e2574c6b2b_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l727_e2574c6b2b_16)
                            value_19 = value_18
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l725_4c74794d5e_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = local_t2p_l726_e7c44aaf9c_1.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_24 + value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l728_caa1846780_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l729_b24802e782_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_35 = local_t2p_l729_b24802e782_33
                            value_36 = local_t2p_l725_4c74794d5e_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = len(value_37.cells)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            value_40 = float(value_39)
                            value_41 = value_35 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l725_4c74794d5e_0.get()
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                value_45 = local_t2p_l729_b24802e782_33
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
                                local_t2p_l730_a369769739_48 = value_48
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l731_e461b371ea_49 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l732_e28acc78b3_50 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_52 = local_t2p_l732_e28acc78b3_50
                                            value_53 = local_t2p_l726_e7c44aaf9c_1.get()
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            value_55 = len(value_54.cells)
                                            value_56 = int(value_55) & ((1 << 64) - 1)
                                            value_57 = float(value_56)
                                            value_58 = value_52 < value_57
                                            value_59 = value_58
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_59:
                                            break
                                        try:
                                            def value_60():
                                                nonlocal local_t2p_l729_b24802e782_33, local_t2p_l730_a369769739_48, local_t2p_l731_e461b371ea_49, local_t2p_l732_e28acc78b3_50
                                                try:
                                                    value_61 = local_t2p_l728_caa1846780_32.get()
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l729_b24802e782_33
                                                    value_64 = local_t2p_l732_e28acc78b3_50
                                                    value_65 = value_63 + value_64
                                                    value_66 = value_65
                                                    if math.isnan(value_66):
                                                        value_66 = 0
                                                    elif math.isinf(value_66):
                                                        value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                                    else:
                                                        value_66 = int(value_66)
                                                    value_67 = int(value_66) & ((1 << 64) - 1)
                                                    if value_67 < 0 or value_67 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_68 = value_62.cells[value_67].get()
                                                    value_69 = local_t2p_l730_a369769739_48
                                                    value_70 = local_t2p_l726_e7c44aaf9c_1.get()
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    value_72 = local_t2p_l732_e28acc78b3_50
                                                    value_73 = value_72
                                                    if math.isnan(value_73):
                                                        value_73 = 0
                                                    elif math.isinf(value_73):
                                                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                    else:
                                                        value_73 = int(value_73)
                                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                                    if value_74 < 0 or value_74 >= len(value_71.cells):
                                                        raise PortableFault(1, None)
                                                    value_75 = value_71.cells[value_74].get()
                                                    value_76 = value_69 * value_75
                                                    value_77 = value_68 + value_76
                                                    value_78 = local_t2p_l731_e461b371ea_49
                                                    value_79 = value_77 + value_78
                                                    local_t2p_l733_6213e045f8_79 = value_79
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_81 = local_t2p_l733_6213e045f8_79
                                                    value_82 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                                    if value_82 == 0.0:
                                                        value_83 = float('nan')
                                                    else:
                                                        try:
                                                            value_83 = math.fmod(value_81, value_82)
                                                        except ValueError:
                                                            value_83 = float('nan')
                                                    local_t2p_l734_5594816b35_83 = value_83
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_85 = None
                                                    try:
                                                        value_87 = local_t2p_l728_caa1846780_32.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_86 = value_88
                                                    except PortableFault as value_89:
                                                        value_85 = value_89
                                                        value_86 = None
                                                    value_90 = local_t2p_l729_b24802e782_33
                                                    value_91 = local_t2p_l732_e28acc78b3_50
                                                    value_92 = value_90 + value_91
                                                    value_93 = value_92
                                                    if math.isnan(value_93):
                                                        value_93 = 0
                                                    elif math.isinf(value_93):
                                                        value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                    else:
                                                        value_93 = int(value_93)
                                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                                    value_95 = local_t2p_l734_5594816b35_83
                                                    if value_85 is not None:
                                                        raise value_85
                                                    if value_94 < 0 or value_94 >= len(value_86.cells):
                                                        raise PortableFault(1, None)
                                                    value_86.cells[value_94].value = value_95
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_96 = local_t2p_l733_6213e045f8_79
                                                    value_97 = local_t2p_l734_5594816b35_83
                                                    value_98 = value_96 - value_97
                                                    value_99 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                                    if value_99 == 0.0:
                                                        value_100 = float('nan') if value_98 == 0.0 or math.isnan(value_98) else math.copysign(float('inf'), value_98 * math.copysign(1.0, value_99))
                                                    else:
                                                        value_100 = value_98 / value_99
                                                    local_t2p_l731_e461b371ea_49 = value_100
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_60()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_101():
                                                nonlocal local_t2p_l729_b24802e782_33, local_t2p_l730_a369769739_48, local_t2p_l731_e461b371ea_49, local_t2p_l732_e28acc78b3_50
                                                try:
                                                    value_102 = local_t2p_l732_e28acc78b3_50
                                                    value_103 = value_102 + 1.0
                                                    local_t2p_l732_e28acc78b3_50 = value_103
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_101()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_104 = local_t2p_l729_b24802e782_33
                                value_105 = local_t2p_l726_e7c44aaf9c_1.get()
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                value_107 = len(value_106.cells)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                value_109 = float(value_108)
                                value_110 = value_104 + value_109
                                local_t2p_l735_f2e3b34d93_110 = value_110
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_112 = local_t2p_l731_e461b371ea_49
                                        value_113 = value_112 > 0.0
                                        value_114 = value_113
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_114:
                                        break
                                    try:
                                        def value_115():
                                            nonlocal local_t2p_l729_b24802e782_33, local_t2p_l730_a369769739_48, local_t2p_l731_e461b371ea_49, local_t2p_l735_f2e3b34d93_110
                                            try:
                                                value_116 = local_t2p_l728_caa1846780_32.get()
                                                if value_116 is None:
                                                    raise PortableFault(1, None)
                                                value_117 = value_116.get()
                                                value_118 = local_t2p_l735_f2e3b34d93_110
                                                value_119 = value_118
                                                if math.isnan(value_119):
                                                    value_119 = 0
                                                elif math.isinf(value_119):
                                                    value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                else:
                                                    value_119 = int(value_119)
                                                value_120 = int(value_119) & ((1 << 64) - 1)
                                                if value_120 < 0 or value_120 >= len(value_117.cells):
                                                    raise PortableFault(1, None)
                                                value_121 = value_117.cells[value_120].get()
                                                value_122 = local_t2p_l731_e461b371ea_49
                                                value_123 = value_121 + value_122
                                                local_t2p_l736_ceda6febf0_123 = value_123
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_125 = local_t2p_l736_ceda6febf0_123
                                                value_126 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                                if value_126 == 0.0:
                                                    value_127 = float('nan')
                                                else:
                                                    try:
                                                        value_127 = math.fmod(value_125, value_126)
                                                    except ValueError:
                                                        value_127 = float('nan')
                                                local_t2p_l737_ae3796d40f_127 = value_127
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_129 = None
                                                try:
                                                    value_131 = local_t2p_l728_caa1846780_32.get()
                                                    if value_131 is None:
                                                        raise PortableFault(1, None)
                                                    value_132 = value_131.get()
                                                    value_130 = value_132
                                                except PortableFault as value_133:
                                                    value_129 = value_133
                                                    value_130 = None
                                                value_134 = local_t2p_l735_f2e3b34d93_110
                                                value_135 = value_134
                                                if math.isnan(value_135):
                                                    value_135 = 0
                                                elif math.isinf(value_135):
                                                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                                else:
                                                    value_135 = int(value_135)
                                                value_136 = int(value_135) & ((1 << 64) - 1)
                                                value_137 = local_t2p_l737_ae3796d40f_127
                                                if value_129 is not None:
                                                    raise value_129
                                                if value_136 < 0 or value_136 >= len(value_130.cells):
                                                    raise PortableFault(1, None)
                                                value_130.cells[value_136].value = value_137
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_138 = local_t2p_l736_ceda6febf0_123
                                                value_139 = local_t2p_l737_ae3796d40f_127
                                                value_140 = value_138 - value_139
                                                value_141 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                                if value_141 == 0.0:
                                                    value_142 = float('nan') if value_140 == 0.0 or math.isnan(value_140) else math.copysign(float('inf'), value_140 * math.copysign(1.0, value_141))
                                                else:
                                                    value_142 = value_140 / value_141
                                                local_t2p_l731_e461b371ea_49 = value_142
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_143 = local_t2p_l735_f2e3b34d93_110
                                                value_144 = value_143 + 1.0
                                                local_t2p_l735_f2e3b34d93_110 = value_144
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_115()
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
                                value_145 = local_t2p_l729_b24802e782_33
                                value_146 = value_145 + 1.0
                                local_t2p_l729_b24802e782_33 = value_146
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
                value_147 = local_t2p_l728_caa1846780_32.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_148)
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

def fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83(state, local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83"
    with state._heap.frame(state, (local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l739_4aee615c49_1.get()
                if 16.0 == 0.0:
                    value_4 = float('nan')
                else:
                    try:
                        value_4 = math.fmod(value_3, 16.0)
                    except ValueError:
                        value_4 = float('nan')
                local_t2p_l740_230f100a43_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l739_4aee615c49_1.get()
                value_7 = local_t2p_l740_230f100a43_4
                value_8 = value_6 - value_7
                if 16.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 16.0))
                else:
                    value_9 = value_8 / 16.0
                local_t2p_l741_e8080ec6eb_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l741_e8080ec6eb_9
                value_12 = local_t2p_l738_fd51c84d26_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_11 >= value_16
                if value_17:
                    try:
                        return 0.0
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
                value_18 = local_t2p_l738_fd51c84d26_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = local_t2p_l741_e8080ec6eb_9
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
                local_t2p_l742_10aee942ea_23 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l742_10aee942ea_23
                value_26 = local_t2p_l742_10aee942ea_23
                value_27 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l740_230f100a43_4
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
                if value_32 == 0.0:
                    value_33 = float('nan')
                else:
                    try:
                        value_33 = math.fmod(value_26, value_32)
                    except ValueError:
                        value_33 = float('nan')
                value_34 = value_25 - value_33
                value_35 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = local_t2p_l740_230f100a43_4
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_40 = value_36.cells[value_39].get()
                if value_40 == 0.0:
                    value_41 = float('nan') if value_34 == 0.0 or math.isnan(value_34) else math.copysign(float('inf'), value_34 * math.copysign(1.0, value_40))
                else:
                    value_41 = value_34 / value_40
                if 2.0 == 0.0:
                    value_42 = float('nan')
                else:
                    try:
                        value_42 = math.fmod(value_41, 2.0)
                    except ValueError:
                        value_42 = float('nan')
                return value_42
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

def fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46"
    with state._heap.frame(state, (local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l744_2ee26dfba0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_4, value_6)
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = _Vector([], 0)
                                        local_t2p_l745_f8b0d923a9_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_11 = _roots.keep(local_t2p_l745_f8b0d923a9_9)
                                    value_12 = value_11
                                value_13 = local_t2p_l743_aba8945b7f_0.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_12, value_15))
                                local_t2p_l746_59fb67cb5d_16 = _roots.bind(_Cell(value_16))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l746_59fb67cb5d_16)
                            value_19 = value_18
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l744_2ee26dfba0_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 == 1.0
                if value_25:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l743_aba8945b7f_0.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l744_2ee26dfba0_1.get()
                            _stmt_stack[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = 0.0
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
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, value_27, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l747_6887dac200_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l747_6887dac200_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_36 = local_t2p_l747_6887dac200_34
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l747_6887dac200_34
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_38, value_43))
                                    local_t2p_l748_c69dc87999_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l748_c69dc87999_44)
                                value_47 = value_46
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
                value_48 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l749_43b5bcfde9_54 = value_54
                _roots.scopes[-1].append(local_t2p_l749_43b5bcfde9_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_56 = _Vector([], 0)
                        local_t2p_l750_a99328a5cb_56 = _roots.bind(_Cell(value_56))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l750_a99328a5cb_56)
                    value_59 = value_58
                local_t2p_l751_0ff01b33b6_59 = _roots.bind(_Cell(value_59))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_61 = local_t2p_l743_aba8945b7f_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_63 = len(value_62.cells)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    value_65 = float(value_64)
                    value_66 = value_65 * 16.0
                    value_67 = value_66 - 1.0
                    local_t2p_l752_f592c34038_67 = value_67
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_69 = local_t2p_l752_f592c34038_67
                            value_70 = value_69 >= 0.0
                            value_71 = value_70
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_71:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l751_0ff01b33b6_59.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(2.0)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l743_aba8945b7f_0.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l752_f592c34038_67
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83(state, value_76, value_78)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_73, value_74, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l751_0ff01b33b6_59.value = value_81
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_82 = local_t2p_l751_0ff01b33b6_59.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = local_t2p_l744_2ee26dfba0_1.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_83, value_85)
                                value_87 = value_86 >= 0.0
                                if value_87:
                                    with _roots.heap.statement_context:
                                        value_88 = local_t2p_l751_0ff01b33b6_59.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l744_2ee26dfba0_1.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_89, value_91)
                                        _stmt_stack[-1].append(value_92)
                                        local_t2p_l751_0ff01b33b6_59.value = value_92
                                    try:
                                        value_93 = local_t2p_l752_f592c34038_67
                                        if 16.0 == 0.0:
                                            value_94 = float('nan')
                                        else:
                                            try:
                                                value_94 = math.fmod(value_93, 16.0)
                                            except ValueError:
                                                value_94 = float('nan')
                                        local_t2p_l753_373fe7cb50_94 = value_94
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_96 = local_t2p_l752_f592c34038_67
                                        value_97 = local_t2p_l753_373fe7cb50_94
                                        value_98 = value_96 - value_97
                                        if 16.0 == 0.0:
                                            value_99 = float('nan') if value_98 == 0.0 or math.isnan(value_98) else math.copysign(float('inf'), value_98 * math.copysign(1.0, 16.0))
                                        else:
                                            value_99 = value_98 / 16.0
                                        local_t2p_l754_13cbea76dc_99 = value_99
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_101 = None
                                        try:
                                            value_103 = local_t2p_l749_43b5bcfde9_54
                                            if value_103 is None:
                                                raise PortableFault(1, None)
                                            value_104 = value_103.get()
                                            value_102 = value_104
                                        except PortableFault as value_105:
                                            value_101 = value_105
                                            value_102 = None
                                        value_106 = local_t2p_l754_13cbea76dc_99
                                        value_107 = value_106
                                        if math.isnan(value_107):
                                            value_107 = 0
                                        elif math.isinf(value_107):
                                            value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                        else:
                                            value_107 = int(value_107)
                                        value_108 = int(value_107) & ((1 << 64) - 1)
                                        value_109 = local_t2p_l749_43b5bcfde9_54
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_111 = local_t2p_l754_13cbea76dc_99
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
                                        value_115 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_116 = value_115.get()
                                        value_117 = local_t2p_l753_373fe7cb50_94
                                        value_118 = value_117
                                        if math.isnan(value_118):
                                            value_118 = 0
                                        elif math.isinf(value_118):
                                            value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                                        else:
                                            value_118 = int(value_118)
                                        value_119 = int(value_118) & ((1 << 64) - 1)
                                        if value_119 < 0 or value_119 >= len(value_116.cells):
                                            raise PortableFault(1, None)
                                        value_120 = value_116.cells[value_119].get()
                                        value_121 = value_114 + value_120
                                        if value_101 is not None:
                                            raise value_101
                                        if value_108 < 0 or value_108 >= len(value_102.cells):
                                            raise PortableFault(1, None)
                                        value_102.cells[value_108].value = value_121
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
                                value_122 = local_t2p_l752_f592c34038_67
                                value_123 = value_122 - 1.0
                                local_t2p_l752_f592c34038_67 = value_123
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
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l749_43b5bcfde9_54
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l751_0ff01b33b6_59.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_126, value_127))
                        local_t2p_l755_ee96717f92_128 = _roots.bind(_Cell(value_128))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l755_ee96717f92_128)
                    value_131 = value_130
                _roots.operands[0].append(value_131)
                return value_131
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, local_t2p_l756_af3588b420_0) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2"
    with state._heap.frame(state, (local_t2p_l756_af3588b420_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l756_af3588b420_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                if value_7:
                    try:
                        return 0.0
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
                value_8 = local_t2p_l756_af3588b420_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = local_t2p_l756_af3588b420_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 - 1.0
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_9.cells):
                    raise PortableFault(1, None)
                value_18 = value_9.cells[value_17].get()
                local_t2p_l757_7ae637eae5_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l758_dbb6fcd482_19 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_21 = local_t2p_l757_7ae637eae5_18
                        value_22 = value_21 > 0.0
                        value_23 = value_22
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_23:
                        break
                    try:
                        try:
                            value_24 = local_t2p_l757_7ae637eae5_18
                            value_25 = local_t2p_l757_7ae637eae5_18
                            if 2.0 == 0.0:
                                value_26 = float('nan')
                            else:
                                try:
                                    value_26 = math.fmod(value_25, 2.0)
                                except ValueError:
                                    value_26 = float('nan')
                            value_27 = value_24 - value_26
                            if 2.0 == 0.0:
                                value_28 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, 2.0))
                            else:
                                value_28 = value_27 / 2.0
                            local_t2p_l757_7ae637eae5_18 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_29 = local_t2p_l758_dbb6fcd482_19
                            value_30 = value_29 + 1.0
                            local_t2p_l758_dbb6fcd482_19 = value_30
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
                value_31 = local_t2p_l756_af3588b420_0.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 - 1.0
                value_37 = value_36 * 16.0
                value_38 = local_t2p_l758_dbb6fcd482_19
                value_39 = value_37 + value_38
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

def fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, local_t2p_l759_cb36c8a1f3_0, local_t2p_l760_affd952862_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8"
    with state._heap.frame(state, (local_t2p_l759_cb36c8a1f3_0, local_t2p_l760_affd952862_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l759_cb36c8a1f3_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l761_f1fa3d661f_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l761_f1fa3d661f_9)
                            value_12 = value_11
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l760_affd952862_1.get()
                if 16.0 == 0.0:
                    value_14 = float('nan')
                else:
                    try:
                        value_14 = math.fmod(value_13, 16.0)
                    except ValueError:
                        value_14 = float('nan')
                local_t2p_l762_958dc011ef_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l760_affd952862_1.get()
                value_17 = local_t2p_l762_958dc011ef_14
                value_18 = value_16 - value_17
                if 16.0 == 0.0:
                    value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 16.0))
                else:
                    value_19 = value_18 / 16.0
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l763_8a8c0ae1d2_21 = value_21
                _roots.scopes[-1].append(local_t2p_l763_8a8c0ae1d2_21)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l764_cc48d4c60a_22 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l765_375e29e749_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l765_375e29e749_23
                            value_26 = local_t2p_l759_cb36c8a1f3_0.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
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
                                value_33 = local_t2p_l759_cb36c8a1f3_0.get()
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_35 = local_t2p_l765_375e29e749_23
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
                                value_39 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_41 = local_t2p_l762_958dc011ef_14
                                value_42 = value_41
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                if value_43 < 0 or value_43 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_44 = value_40.cells[value_43].get()
                                value_45 = value_38 * value_44
                                value_46 = local_t2p_l764_cc48d4c60a_22
                                value_47 = value_45 + value_46
                                local_t2p_l766_b9767ceb6a_47 = value_47
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_49 = local_t2p_l766_b9767ceb6a_47
                                value_50 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                if value_50 == 0.0:
                                    value_51 = float('nan')
                                else:
                                    try:
                                        value_51 = math.fmod(value_49, value_50)
                                    except ValueError:
                                        value_51 = float('nan')
                                local_t2p_l767_4e0b331f2b_51 = value_51
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l763_8a8c0ae1d2_21
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l767_4e0b331f2b_51
                                value_56 = value_54.capacity
                                try:
                                    value_54.cells.append(_Cell(value_55))
                                    value_57 = len(value_54.cells)
                                    value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                    if value_54.capacity != value_56:
                                        value_54.owner = object()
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
                                value_58 = local_t2p_l766_b9767ceb6a_47
                                value_59 = local_t2p_l767_4e0b331f2b_51
                                value_60 = value_58 - value_59
                                value_61 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                if value_61 == 0.0:
                                    value_62 = float('nan') if value_60 == 0.0 or math.isnan(value_60) else math.copysign(float('inf'), value_60 * math.copysign(1.0, value_61))
                                else:
                                    value_62 = value_60 / value_61
                                local_t2p_l764_cc48d4c60a_22 = value_62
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
                                value_63 = local_t2p_l765_375e29e749_23
                                value_64 = value_63 + 1.0
                                local_t2p_l765_375e29e749_23 = value_64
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
                value_65 = local_t2p_l764_cc48d4c60a_22
                value_66 = value_65 > 0.0
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l763_8a8c0ae1d2_21
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l764_cc48d4c60a_22
                        value_70 = value_68.capacity
                        try:
                            value_68.cells.append(_Cell(value_69))
                            value_71 = len(value_68.cells)
                            value_68.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                            if value_68.capacity != value_70:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l763_8a8c0ae1d2_21
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_73)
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

def fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e"
    with state._heap.frame(state, (local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l769_9461ad846f_1.get()
                if 16.0 == 0.0:
                    value_4 = float('nan')
                else:
                    try:
                        value_4 = math.fmod(value_3, 16.0)
                    except ValueError:
                        value_4 = float('nan')
                local_t2p_l770_844ab64cac_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l769_9461ad846f_1.get()
                value_7 = local_t2p_l770_844ab64cac_4
                value_8 = value_6 - value_7
                if 16.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 16.0))
                else:
                    value_9 = value_8 / 16.0
                local_t2p_l771_ef86241590_9 = value_9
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
                        local_t2p_l772_01e028b4d2_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l772_01e028b4d2_11)
                    value_14 = value_13
                local_t2p_l773_25a2d54c13_14 = value_14
                _roots.scopes[-1].append(local_t2p_l773_25a2d54c13_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_16 = local_t2p_l771_ef86241590_9
                    local_t2p_l774_f1bfee5ad1_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l774_f1bfee5ad1_16
                            value_19 = local_t2p_l768_78a200b398_0.get()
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
                                value_26 = local_t2p_l770_844ab64cac_4
                                value_27 = value_26 == 0.0
                                if value_27:
                                    with _roots.heap.statement_context:
                                        value_28 = local_t2p_l773_25a2d54c13_14
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l768_78a200b398_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l774_f1bfee5ad1_16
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
                                        value_36 = value_29.capacity
                                        try:
                                            value_29.cells.append(_Cell(value_35))
                                            value_37 = len(value_29.cells)
                                            value_29.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                                            if value_29.capacity != value_36:
                                                value_29.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_38 = local_t2p_l768_78a200b398_0.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = local_t2p_l774_f1bfee5ad1_16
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
                                        value_44 = local_t2p_l768_78a200b398_0.get()
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_46 = local_t2p_l774_f1bfee5ad1_16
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
                                        value_50 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        value_52 = local_t2p_l770_844ab64cac_4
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
                                        if value_55 == 0.0:
                                            value_56 = float('nan')
                                        else:
                                            try:
                                                value_56 = math.fmod(value_49, value_55)
                                            except ValueError:
                                                value_56 = float('nan')
                                        value_57 = value_43 - value_56
                                        value_58 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        value_60 = local_t2p_l770_844ab64cac_4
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
                                        if value_63 == 0.0:
                                            value_64 = float('nan') if value_57 == 0.0 or math.isnan(value_57) else math.copysign(float('inf'), value_57 * math.copysign(1.0, value_63))
                                        else:
                                            value_64 = value_57 / value_63
                                        local_t2p_l775_706758f197_64 = value_64
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l774_f1bfee5ad1_16
                                        value_67 = value_66 + 1.0
                                        value_68 = local_t2p_l768_78a200b398_0.get()
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = len(value_69.cells)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        value_72 = float(value_71)
                                        value_73 = value_67 < value_72
                                        if value_73:
                                            value_75 = local_t2p_l768_78a200b398_0.get()
                                            _stmt_stack[-1].append(value_75)
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = local_t2p_l774_f1bfee5ad1_16
                                            value_78 = value_77 + 1.0
                                            value_79 = value_78
                                            if math.isnan(value_79):
                                                value_79 = 0
                                            elif math.isinf(value_79):
                                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                            else:
                                                value_79 = int(value_79)
                                            value_80 = int(value_79) & ((1 << 64) - 1)
                                            if value_80 < 0 or value_80 >= len(value_76.cells):
                                                raise PortableFault(1, None)
                                            value_81 = value_76.cells[value_80].get()
                                            value_82 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                            _stmt_stack[-1].append(value_82)
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = local_t2p_l770_844ab64cac_4
                                            value_85 = value_84
                                            if math.isnan(value_85):
                                                value_85 = 0
                                            elif math.isinf(value_85):
                                                value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                            else:
                                                value_85 = int(value_85)
                                            value_86 = int(value_85) & ((1 << 64) - 1)
                                            if value_86 < 0 or value_86 >= len(value_83.cells):
                                                raise PortableFault(1, None)
                                            value_87 = value_83.cells[value_86].get()
                                            if value_87 == 0.0:
                                                value_88 = float('nan')
                                            else:
                                                try:
                                                    value_88 = math.fmod(value_81, value_87)
                                                except ValueError:
                                                    value_88 = float('nan')
                                            value_89 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61.get()
                                            _stmt_stack[-1].append(value_89)
                                            if value_89 is None:
                                                raise PortableFault(1, None)
                                            value_90 = value_89.get()
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = local_t2p_l770_844ab64cac_4
                                            value_92 = 16.0 - value_91
                                            value_93 = value_92
                                            if math.isnan(value_93):
                                                value_93 = 0
                                            elif math.isinf(value_93):
                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                            else:
                                                value_93 = int(value_93)
                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                            if value_94 < 0 or value_94 >= len(value_90.cells):
                                                raise PortableFault(1, None)
                                            value_95 = value_90.cells[value_94].get()
                                            value_96 = value_88 * value_95
                                            value_74 = value_96
                                        else:
                                            value_74 = 0.0
                                        local_t2p_l776_8a3d472d54_96 = value_74
                                    with _roots.heap.statement_context:
                                        value_98 = local_t2p_l773_25a2d54c13_14
                                        if value_98 is None:
                                            raise PortableFault(1, None)
                                        value_99 = value_98.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = local_t2p_l775_706758f197_64
                                        value_101 = local_t2p_l776_8a3d472d54_96
                                        value_102 = value_100 + value_101
                                        value_103 = value_99.capacity
                                        try:
                                            value_99.cells.append(_Cell(value_102))
                                            value_104 = len(value_99.cells)
                                            value_99.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                            if value_99.capacity != value_103:
                                                value_99.owner = object()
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
                                value_105 = local_t2p_l774_f1bfee5ad1_16
                                value_106 = value_105 + 1.0
                                local_t2p_l774_f1bfee5ad1_16 = value_106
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
                value_107 = local_t2p_l773_25a2d54c13_14
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_108)
                _stmt_stack[-1].append(value_109)
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b"
    with state._heap.frame(state, (local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l780_fbfd6948bc_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l780_fbfd6948bc_4)
                    value_7 = value_6
                local_t2p_l781_c47e86511d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l781_c47e86511d_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l782_9fb05ece17_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l782_9fb05ece17_8
                            value_11 = local_t2p_l779_c8c1da2317_2.get()
                            value_12 = value_10 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l781_c47e86511d_7
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l782_9fb05ece17_8
                                value_17 = local_t2p_l778_53aa33fb10_1.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = len(value_18.cells)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                value_21 = float(value_20)
                                value_22 = value_16 < value_21
                                if value_22:
                                    value_24 = local_t2p_l778_53aa33fb10_1.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l782_9fb05ece17_8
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
                                    value_23 = value_29
                                else:
                                    value_23 = 0.0
                                value_30 = value_15.capacity
                                try:
                                    value_15.cells.append(_Cell(value_23))
                                    value_31 = len(value_15.cells)
                                    value_15.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                                    if value_15.capacity != value_30:
                                        value_15.owner = object()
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
                                value_32 = local_t2p_l782_9fb05ece17_8
                                value_33 = value_32 + 1.0
                                local_t2p_l782_9fb05ece17_8 = value_33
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
                value_34 = local_t2p_l777_73013fae5a_0.get()
                value_35 = not (value_34)
                if value_35:
                    try:
                        value_36 = local_t2p_l781_c47e86511d_7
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
                local_t2p_l783_2669cbf378_36 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l784_c1f4f6aa18_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_39 = local_t2p_l784_c1f4f6aa18_37
                            value_40 = local_t2p_l779_c8c1da2317_2.get()
                            value_41 = value_39 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            try:
                                value_43 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                value_44 = value_43 - 1.0
                                value_45 = local_t2p_l781_c47e86511d_7
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l784_c1f4f6aa18_37
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_44 - value_50
                                value_52 = local_t2p_l783_2669cbf378_36
                                value_53 = value_51 + value_52
                                local_t2p_l785_e1d90031cb_53 = value_53
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l785_e1d90031cb_53
                                value_56 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                value_57 = value_55 >= value_56
                                if value_57:
                                    try:
                                        value_58 = None
                                        try:
                                            value_60 = local_t2p_l781_c47e86511d_7
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            value_59 = value_61
                                        except PortableFault as value_62:
                                            value_58 = value_62
                                            value_59 = None
                                        value_63 = local_t2p_l784_c1f4f6aa18_37
                                        value_64 = value_63
                                        if math.isnan(value_64):
                                            value_64 = 0
                                        elif math.isinf(value_64):
                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                        else:
                                            value_64 = int(value_64)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        value_66 = local_t2p_l785_e1d90031cb_53
                                        value_67 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364.get()
                                        value_68 = value_66 - value_67
                                        if value_58 is not None:
                                            raise value_58
                                        if value_65 < 0 or value_65 >= len(value_59.cells):
                                            raise PortableFault(1, None)
                                        value_59.cells[value_65].value = value_68
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l783_2669cbf378_36 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    try:
                                        value_69 = None
                                        try:
                                            value_71 = local_t2p_l781_c47e86511d_7
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71.get()
                                            value_70 = value_72
                                        except PortableFault as value_73:
                                            value_69 = value_73
                                            value_70 = None
                                        value_74 = local_t2p_l784_c1f4f6aa18_37
                                        value_75 = value_74
                                        if math.isnan(value_75):
                                            value_75 = 0
                                        elif math.isinf(value_75):
                                            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                        else:
                                            value_75 = int(value_75)
                                        value_76 = int(value_75) & ((1 << 64) - 1)
                                        value_77 = local_t2p_l785_e1d90031cb_53
                                        if value_69 is not None:
                                            raise value_69
                                        if value_76 < 0 or value_76 >= len(value_70.cells):
                                            raise PortableFault(1, None)
                                        value_70.cells[value_76].value = value_77
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l783_2669cbf378_36 = 0.0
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
                            try:
                                value_78 = local_t2p_l784_c1f4f6aa18_37
                                value_79 = value_78 + 1.0
                                local_t2p_l784_c1f4f6aa18_37 = value_79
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
                value_80 = local_t2p_l781_c47e86511d_7
                _roots.operands[0].append(value_80)
                return value_80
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

def fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0(state, local_t2p_l786_6ad99cade3_0):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0"
    with state._heap.frame(state, (local_t2p_l786_6ad99cade3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l786_6ad99cade3_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                local_t2p_l787_046bc2e8f1_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l787_046bc2e8f1_6
                value_9 = value_8 == 0.0
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l786_6ad99cade3_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l787_046bc2e8f1_6
                    value_14 = value_13 - 1.0
                    value_15 = value_14
                    if math.isnan(value_15):
                        value_15 = 0
                    elif math.isinf(value_15):
                        value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                    else:
                        value_15 = int(value_15)
                    value_16 = int(value_15) & ((1 << 64) - 1)
                    if value_16 < 0 or value_16 >= len(value_12.cells):
                        raise PortableFault(1, None)
                    value_17 = value_12.cells[value_16].get()
                    value_18 = value_17 < 32768.0
                    value_10 = value_18
                if value_10:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l786_6ad99cade3_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_21))
                                local_t2p_l788_cc7389185a_22 = _roots.bind(_Cell(value_22))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l788_cc7389185a_22)
                            value_25 = value_24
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
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l786_6ad99cade3_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l787_046bc2e8f1_6
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, value_26, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l789_b9b5eeef75_31 = value_31
                _roots.scopes[-1].append(local_t2p_l789_b9b5eeef75_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = local_t2p_l789_b9b5eeef75_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(True, value_35))
                        local_t2p_l790_c854a6275b_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l790_c854a6275b_36)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc"
    with state._heap.frame(state, (local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l793_344a959441_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = len(value_7.cells)
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = local_t2p_l795_04ea3e215e_4.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_10 > value_15
                if value_16:
                    value_18 = local_t2p_l793_344a959441_2.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = len(value_19.cells)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_17 = value_22
                else:
                    value_23 = local_t2p_l795_04ea3e215e_4.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_17 = value_27
                value_28 = value_17 + 1.0
                local_t2p_l796_5bc983b448_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l792_e80decd9ae_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l793_344a959441_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l796_5bc983b448_28
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, value_31, value_33, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l797_4bfa0013d6_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l794_27b0d47a26_3.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l795_04ea3e215e_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l796_5bc983b448_28
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, value_39, value_41, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l798_4cfe301086_44 = _roots.bind(_Cell(value_44))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = _Vector([], 0)
                        local_t2p_l799_63244c57b8_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l799_63244c57b8_46)
                    value_49 = value_48
                local_t2p_l800_01416cdfca_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l801_04995216b3_50 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_52 = local_t2p_l801_04995216b3_50
                            value_53 = local_t2p_l796_5bc983b448_28
                            value_54 = value_52 < value_53
                            value_55 = value_54
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_55:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_56 = local_t2p_l791_77a3dcc44d_0.get()
                                value_57 = value_56 == "And"
                                if value_57:
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l800_01416cdfca_49.get()
                                        _stmt_stack[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l797_4bfa0013d6_36.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l801_04995216b3_50
                                        value_63 = value_62
                                        if math.isnan(value_63):
                                            value_63 = 0
                                        elif math.isinf(value_63):
                                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                        else:
                                            value_63 = int(value_63)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        if value_64 < 0 or value_64 >= len(value_61.cells):
                                            raise PortableFault(1, None)
                                        value_65 = value_61.cells[value_64].get()
                                        value_66 = value_65
                                        if math.isnan(value_66):
                                            value_66 = 0
                                        elif math.isinf(value_66):
                                            value_66 = ((1 << 32) - 1) if value_66 > 0 else 0
                                        else:
                                            value_66 = int(value_66)
                                        value_67 = int(value_66) & ((1 << 32) - 1)
                                        value_68 = local_t2p_l798_4cfe301086_44.get()
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l801_04995216b3_50
                                        value_71 = value_70
                                        if math.isnan(value_71):
                                            value_71 = 0
                                        elif math.isinf(value_71):
                                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                        else:
                                            value_71 = int(value_71)
                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                        if value_72 < 0 or value_72 >= len(value_69.cells):
                                            raise PortableFault(1, None)
                                        value_73 = value_69.cells[value_72].get()
                                        value_74 = value_73
                                        if math.isnan(value_74):
                                            value_74 = 0
                                        elif math.isinf(value_74):
                                            value_74 = ((1 << 32) - 1) if value_74 > 0 else 0
                                        else:
                                            value_74 = int(value_74)
                                        value_75 = int(value_74) & ((1 << 32) - 1)
                                        value_76 = value_67 & value_75
                                        value_77 = int(value_76) & ((1 << 32) - 1)
                                        value_78 = float(value_77)
                                        value_79 = value_59.capacity
                                        try:
                                            value_59.cells.append(_Cell(value_78))
                                            value_80 = len(value_59.cells)
                                            value_59.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                                            if value_59.capacity != value_79:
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
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l791_77a3dcc44d_0.get()
                                        value_82 = value_81 == "Or"
                                        if value_82:
                                            def value_83():
                                                nonlocal local_t2p_l796_5bc983b448_28, local_t2p_l801_04995216b3_50
                                                with _roots.heap.statement_context:
                                                    value_84 = local_t2p_l800_01416cdfca_49.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l797_4bfa0013d6_36.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l801_04995216b3_50
                                                    value_89 = value_88
                                                    if math.isnan(value_89):
                                                        value_89 = 0
                                                    elif math.isinf(value_89):
                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                    else:
                                                        value_89 = int(value_89)
                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                    if value_90 < 0 or value_90 >= len(value_87.cells):
                                                        raise PortableFault(1, None)
                                                    value_91 = value_87.cells[value_90].get()
                                                    value_92 = value_91
                                                    if math.isnan(value_92):
                                                        value_92 = 0
                                                    elif math.isinf(value_92):
                                                        value_92 = ((1 << 32) - 1) if value_92 > 0 else 0
                                                    else:
                                                        value_92 = int(value_92)
                                                    value_93 = int(value_92) & ((1 << 32) - 1)
                                                    value_94 = local_t2p_l798_4cfe301086_44.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = local_t2p_l801_04995216b3_50
                                                    value_97 = value_96
                                                    if math.isnan(value_97):
                                                        value_97 = 0
                                                    elif math.isinf(value_97):
                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                    else:
                                                        value_97 = int(value_97)
                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                                        raise PortableFault(1, None)
                                                    value_99 = value_95.cells[value_98].get()
                                                    value_100 = value_99
                                                    if math.isnan(value_100):
                                                        value_100 = 0
                                                    elif math.isinf(value_100):
                                                        value_100 = ((1 << 32) - 1) if value_100 > 0 else 0
                                                    else:
                                                        value_100 = int(value_100)
                                                    value_101 = int(value_100) & ((1 << 32) - 1)
                                                    value_102 = value_93 | value_101
                                                    value_103 = int(value_102) & ((1 << 32) - 1)
                                                    value_104 = float(value_103)
                                                    value_105 = value_85.capacity
                                                    try:
                                                        value_85.cells.append(_Cell(value_104))
                                                        value_106 = len(value_85.cells)
                                                        value_85.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                                                        if value_85.capacity != value_105:
                                                            value_85.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_83()
                                        else:
                                            def value_107():
                                                nonlocal local_t2p_l796_5bc983b448_28, local_t2p_l801_04995216b3_50
                                                with _roots.heap.statement_context:
                                                    value_108 = local_t2p_l800_01416cdfca_49.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    if value_108 is None:
                                                        raise PortableFault(1, None)
                                                    value_109 = value_108.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l797_4bfa0013d6_36.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    if value_110 is None:
                                                        raise PortableFault(1, None)
                                                    value_111 = value_110.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l801_04995216b3_50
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
                                                    value_116 = value_115
                                                    if math.isnan(value_116):
                                                        value_116 = 0
                                                    elif math.isinf(value_116):
                                                        value_116 = ((1 << 32) - 1) if value_116 > 0 else 0
                                                    else:
                                                        value_116 = int(value_116)
                                                    value_117 = int(value_116) & ((1 << 32) - 1)
                                                    value_118 = local_t2p_l798_4cfe301086_44.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    if value_118 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_118.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = local_t2p_l801_04995216b3_50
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
                                                    value_124 = value_123
                                                    if math.isnan(value_124):
                                                        value_124 = 0
                                                    elif math.isinf(value_124):
                                                        value_124 = ((1 << 32) - 1) if value_124 > 0 else 0
                                                    else:
                                                        value_124 = int(value_124)
                                                    value_125 = int(value_124) & ((1 << 32) - 1)
                                                    value_126 = value_117 ^ value_125
                                                    value_127 = int(value_126) & ((1 << 32) - 1)
                                                    value_128 = float(value_127)
                                                    value_129 = value_109.capacity
                                                    try:
                                                        value_109.cells.append(_Cell(value_128))
                                                        value_130 = len(value_109.cells)
                                                        value_109.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                                                        if value_109.capacity != value_129:
                                                            value_109.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_107()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l801_04995216b3_50
                                value_132 = value_131 + 1.0
                                local_t2p_l801_04995216b3_50 = value_132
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
                value_133 = local_t2p_l800_01416cdfca_49.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0(state, value_134)
                _stmt_stack[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64(state) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 65536.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f(state):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 512.0, 1024.0, 2048.0, 4096.0, 8192.0, 16384.0, 32768.0,)]
                        value_2 = _Vector(value_1, 16)
                        local_t2p_l71351_45f82a30e1_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71351_45f82a30e1_2)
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

def fn_t2p_rt_bigint_kernel_ts_t2p_u7432705f727_752f989b43(state) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_t2p_u7432705f727_752f989b43"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64(state)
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

def fn_t2p_rt_bigint_kernel_ts_t2p_u7432705f727_909f0ea0ca(state):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_t2p_u7432705f727_909f0ea0ca"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f(state)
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
