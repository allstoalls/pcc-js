# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356637303732366636333635373337333566373437335f73343836663733373434353665373636393732366636653664363536653734353236353730366337393566333133393331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356637303732366636333635373337333566373437335f7334383666373337343435366537363639373236663665366436353665373434333638363136653637363535663332333933303330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(2)

    @property
    def _slot_appended_278ac2a499(self):
        return self._cell(3)

    @property
    def _slot_inherited_46b2e93c2f(self):
        return self._cell(4)

def fn_t2p_rt_host_process_ts_hostProcessArgume_78d28acaff(state):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessArgume_78d28acaff"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(_host_process("arguments", None, state._entry_mode, 1, "t2p: native process arguments are unavailable"))
                        value_2 = _roots.keep(_Vector([_Cell(item) for item in value_1], len(value_1)))
                        local_t2p_l7251_46f243a554_2 = _roots.bind(_Cell(value_2))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7251_46f243a554_2)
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

def fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, local_t2p_l7252_063b238aa4_0):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c"
    with state._heap.frame(state, (local_t2p_l7252_063b238aa4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7253_8e8901ebb7_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l7253_8e8901ebb7_1
                            value_4 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_11 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    value_13 = local_t2p_l7253_8e8901ebb7_1
                                    value_14 = value_13
                                    if math.isnan(value_14):
                                        value_14 = 0
                                    elif math.isinf(value_14):
                                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                    else:
                                        value_14 = int(value_14)
                                    value_15 = int(value_14) & ((1 << 64) - 1)
                                    if value_15 < 0 or value_15 >= len(value_12.cells):
                                        raise PortableFault(1, None)
                                    value_16 = value_12.cells[value_15].get()
                                    local_t2p_l7254_57e72759bc_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l7254_57e72759bc_16.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                    value_21 = local_t2p_l7252_063b238aa4_0.get()
                                    value_22 = value_20 == value_21
                                    if value_22:
                                        def value_23():
                                            nonlocal local_t2p_l7253_8e8901ebb7_1
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_24 = local_t2p_l7254_57e72759bc_16.get()
                                                        _stmt_stack[-1].append(value_24)
                                                        if value_24 is None:
                                                            raise PortableFault(1, None)
                                                        value_25 = value_24.get()
                                                        _stmt_stack[-1].append(value_25)
                                                        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                                                        value_27 = local_t2p_l7254_57e72759bc_16.get()
                                                        _stmt_stack[-1].append(value_27)
                                                        if value_27 is None:
                                                            raise PortableFault(1, None)
                                                        value_28 = value_27.get()
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                                        if value_29:
                                                            value_31 = local_t2p_l7254_57e72759bc_16.get()
                                                            _stmt_stack[-1].append(value_31)
                                                            if value_31 is None:
                                                                raise PortableFault(1, None)
                                                            value_32 = value_31.get()
                                                            _stmt_stack[-1].append(value_32)
                                                            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                                            value_30 = value_33
                                                        else:
                                                            value_30 = ""
                                                        value_34 = _roots.keep(Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_26, value_30))
                                                        local_t2p_l7255_729445c99b_34 = _roots.bind(_Cell(value_34))
                                                    value_36 = _roots.keep(local_t2p_l7255_729445c99b_34)
                                                    value_37 = value_36
                                                _roots.operands[0].append(value_37)
                                                return (value_37,)
                                        _forwarded = value_23()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_38 = local_t2p_l7253_8e8901ebb7_1
                                value_39 = value_38 + 1.0
                                local_t2p_l7253_8e8901ebb7_1 = value_39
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l7252_063b238aa4_0.get()
                        value_41 = _roots.keep(_host_process("environment", value_40, state._entry_mode, 1, "t2p: native environment lookup is unavailable"))
                        value_42 = _roots.keep(_Tuple([_Cell(value_41[0]), _Cell(value_41[1])]))
                        local_t2p_l7256_5bff1ac437_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l7256_5bff1ac437_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l7256_5bff1ac437_42
                        value_45 = value_44.cells[0].get()
                        value_46 = local_t2p_l7256_5bff1ac437_42
                        value_47 = value_46.cells[1].get()
                        value_48 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_45, value_47)
                        local_t2p_l7257_d65b9a01a2_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l7257_d65b9a01a2_48)
                    value_51 = value_50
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

def fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d(state, local_t2p_l7258_ca285fa293_0) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d"
    with state._heap.frame(state, (local_t2p_l7258_ca285fa293_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7258_ca285fa293_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l7259_bd2cf03bec_4 = value_4
                _roots.scopes[-1].append(local_t2p_l7259_bd2cf03bec_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = local_t2p_l7258_ca285fa293_0.get()
                        value_7 = _roots.keep(_host_process("environment", value_6, state._entry_mode, 1, "t2p: native environment lookup is unavailable"))
                        value_8 = _roots.keep(_Tuple([_Cell(value_7[0]), _Cell(value_7[1])]))
                        local_t2p_l7260_63d9e0d993_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l7260_63d9e0d993_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l7260_63d9e0d993_8
                        value_11 = value_10.cells[0].get()
                        value_12 = local_t2p_l7260_63d9e0d993_8
                        value_13 = value_12.cells[1].get()
                        value_14 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_11, value_13)
                        local_t2p_l7261_8d9415314b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l7261_8d9415314b_14)
                    value_17 = value_16
                local_t2p_l7262_120001cf2f_17 = value_17
                _roots.scopes[-1].append(local_t2p_l7262_120001cf2f_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l7259_bd2cf03bec_4
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l7262_120001cf2f_17
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = value_21 == value_24
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l7259_bd2cf03bec_4
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                    value_30 = not (value_29)
                    value_31 = value_30
                    if not value_30:
                        value_32 = local_t2p_l7259_bd2cf03bec_4
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                        value_35 = local_t2p_l7262_120001cf2f_17
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = value_34 == value_37
                        value_31 = value_38
                    value_26 = value_31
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

def fn_t2p_rt_host_process_ts_hostProcessEnviro_a3d11b9a37(state):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_a3d11b9a37"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(_host_process("environment_names", None, state._entry_mode, 1, "t2p: native environment names are unavailable"))
                        value_2 = _roots.keep(_Vector([_Cell(item) for item in value_1], len(value_1)))
                        local_t2p_l7263_41ff29cd31_2 = _roots.bind(_Cell(value_2))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7263_41ff29cd31_2)
                    value_5 = value_4
                local_t2p_l7264_53893b7d15_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = _Vector([], 0)
                        local_t2p_l7265_372b13b8b5_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l7265_372b13b8b5_7)
                    value_10 = value_9
                local_t2p_l7266_55502363cb_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7267_864b2534c9_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l7267_864b2534c9_11
                            value_14 = local_t2p_l7264_53893b7d15_5.get()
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
                            try:
                                local_t2p_l7268_9840790f4c_20 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l7269_d1d20a450f_21 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l7269_d1d20a450f_21
                                            value_24 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                            if value_24 is None:
                                                raise PortableFault(1, None)
                                            value_25 = value_24.get()
                                            value_26 = len(value_25.cells)
                                            value_27 = int(value_26) & ((1 << 64) - 1)
                                            value_28 = float(value_27)
                                            value_29 = value_23 < value_28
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
                                                nonlocal local_t2p_l7267_864b2534c9_11, local_t2p_l7268_9840790f4c_20, local_t2p_l7269_d1d20a450f_21
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_32 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                                        if value_32 is None:
                                                            raise PortableFault(1, None)
                                                        value_33 = value_32.get()
                                                        value_34 = local_t2p_l7269_d1d20a450f_21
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
                                                        local_t2p_l7270_b74047fc11_37 = value_37
                                                        _roots.scopes[-1].append(local_t2p_l7270_b74047fc11_37)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l7270_b74047fc11_37
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                                        value_42 = local_t2p_l7264_53893b7d15_5.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l7267_864b2534c9_11
                                                        value_45 = value_44
                                                        if math.isnan(value_45):
                                                            value_45 = 0
                                                        elif math.isinf(value_45):
                                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                        else:
                                                            value_45 = int(value_45)
                                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                                        if value_46 < 0 or value_46 >= len(value_43.cells):
                                                            raise PortableFault(1, None)
                                                        value_47 = value_43.cells[value_46].get()
                                                        value_48 = value_41 == value_47
                                                        value_49 = value_48
                                                        if value_48:
                                                            value_50 = local_t2p_l7270_b74047fc11_37
                                                            if value_50 is None:
                                                                raise PortableFault(1, None)
                                                            value_51 = value_50.get()
                                                            _stmt_stack[-1].append(value_51)
                                                            value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                                            value_53 = not (value_52)
                                                            value_54 = value_53
                                                            if not value_53:
                                                                value_55 = local_t2p_l7270_b74047fc11_37
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                                                value_54 = value_57
                                                            value_49 = value_54
                                                        if value_49:
                                                            try:
                                                                local_t2p_l7268_9840790f4c_20 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                            value_31()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_58():
                                                nonlocal local_t2p_l7267_864b2534c9_11, local_t2p_l7268_9840790f4c_20, local_t2p_l7269_d1d20a450f_21
                                                try:
                                                    value_59 = local_t2p_l7269_d1d20a450f_21
                                                    value_60 = value_59 + 1.0
                                                    local_t2p_l7269_d1d20a450f_21 = value_60
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_58()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l7268_9840790f4c_20
                                if value_61:
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = local_t2p_l7266_55502363cb_10.get()
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l7264_53893b7d15_5.get()
                                        _stmt_stack[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l7267_864b2534c9_11
                                        value_67 = value_66
                                        if math.isnan(value_67):
                                            value_67 = 0
                                        elif math.isinf(value_67):
                                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                        else:
                                            value_67 = int(value_67)
                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                        if value_68 < 0 or value_68 >= len(value_65.cells):
                                            raise PortableFault(1, None)
                                        value_69 = value_65.cells[value_68].get()
                                        value_70 = value_63.capacity
                                        try:
                                            value_63.cells.append(_Cell(value_69))
                                            value_71 = len(value_63.cells)
                                            value_63.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                            if value_63.capacity != value_70:
                                                value_63.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_72 = local_t2p_l7267_864b2534c9_11
                                value_73 = value_72 + 1.0
                                local_t2p_l7267_864b2534c9_11 = value_73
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
                    local_t2p_l7271_58f80ea82f_73 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_75 = local_t2p_l7271_58f80ea82f_73
                            value_76 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            value_78 = len(value_77.cells)
                            value_79 = int(value_78) & ((1 << 64) - 1)
                            value_80 = float(value_79)
                            value_81 = value_75 < value_80
                            value_82 = value_81
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_82:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_83 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    value_85 = local_t2p_l7271_58f80ea82f_73
                                    value_86 = value_85
                                    if math.isnan(value_86):
                                        value_86 = 0
                                    elif math.isinf(value_86):
                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                    else:
                                        value_86 = int(value_86)
                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                    if value_87 < 0 or value_87 >= len(value_84.cells):
                                        raise PortableFault(1, None)
                                    value_88 = value_84.cells[value_87].get()
                                    local_t2p_l7272_a1ab45c335_88 = _roots.bind(_Cell(value_88))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_90 = local_t2p_l7272_a1ab45c335_88.get()
                                    _stmt_stack[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                                    value_93 = value_92
                                    if value_92:
                                        value_94 = local_t2p_l7272_a1ab45c335_88.get()
                                        _stmt_stack[-1].append(value_94)
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94.get()
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = (value_95._fields[3].get() if value_95._addressed & (1 << 3) else value_95._fields[3])
                                        value_93 = value_96
                                    if value_93:
                                        def value_97():
                                            nonlocal local_t2p_l7271_58f80ea82f_73
                                            with _roots.heap.statement_context:
                                                value_98 = local_t2p_l7266_55502363cb_10.get()
                                                _stmt_stack[-1].append(value_98)
                                                if value_98 is None:
                                                    raise PortableFault(1, None)
                                                value_99 = value_98.get()
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = local_t2p_l7272_a1ab45c335_88.get()
                                                _stmt_stack[-1].append(value_100)
                                                if value_100 is None:
                                                    raise PortableFault(1, None)
                                                value_101 = value_100.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                                value_103 = value_99.capacity
                                                try:
                                                    value_99.cells.append(_Cell(value_102))
                                                    value_104 = len(value_99.cells)
                                                    value_99.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                                    if value_99.capacity != value_103:
                                                        value_99.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_97()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_105 = local_t2p_l7271_58f80ea82f_73
                                value_106 = value_105 + 1.0
                                local_t2p_l7271_58f80ea82f_73 = value_106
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
                value_107 = local_t2p_l7266_55502363cb_10.get()
                _roots.operands[0].append(value_107)
                return value_107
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

def fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, local_t2p_l7273_53d5e7ceaf_0, local_t2p_l7274_221f0a1396_1) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_environmentContai_da06c38d36"
    with state._heap.frame(state, (local_t2p_l7273_53d5e7ceaf_0, local_t2p_l7274_221f0a1396_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l7273_53d5e7ceaf_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l7275_498c97f144_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7275_498c97f144_6)
                    value_9 = value_8
                local_t2p_l7276_a70cead3c5_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7276_a70cead3c5_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7277_4891757539_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l7277_4891757539_10
                            value_13 = local_t2p_l7276_a70cead3c5_9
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
                                value_20 = local_t2p_l7276_a70cead3c5_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l7277_4891757539_10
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
                                value_26 = local_t2p_l7274_221f0a1396_1.get()
                                value_27 = value_25 == value_26
                                if value_27:
                                    try:
                                        return True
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
                                value_28 = local_t2p_l7277_4891757539_10
                                value_29 = value_28 + 1.0
                                local_t2p_l7277_4891757539_10 = value_29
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

def fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, local_t2p_l7278_a65c4b6fc1_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a"
    with state._heap.frame(state, (local_t2p_l7278_a65c4b6fc1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l7279_a8e9c40f01_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7279_a8e9c40f01_2)
                    value_5 = value_4
                local_t2p_l7280_0fc31aa055_5 = value_5
                _roots.scopes[-1].append(local_t2p_l7280_0fc31aa055_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7281_afab7bdab2_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l7281_afab7bdab2_6
                            value_9 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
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
                                value_16 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l7281_afab7bdab2_6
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
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l7278_a65c4b6fc1_0.get()
                                value_25 = value_23 != value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l7280_0fc31aa055_5
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                        _stmt_stack[-1].append(value_28)
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l7281_afab7bdab2_6
                                        value_31 = value_30
                                        if math.isnan(value_31):
                                            value_31 = 0
                                        elif math.isinf(value_31):
                                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                        else:
                                            value_31 = int(value_31)
                                        value_32 = int(value_31) & ((1 << 64) - 1)
                                        if value_32 < 0 or value_32 >= len(value_29.cells):
                                            raise PortableFault(1, None)
                                        value_33 = value_29.cells[value_32].get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = value_27.capacity
                                        try:
                                            value_27.cells.append(_Cell(value_33))
                                            value_35 = len(value_27.cells)
                                            value_27.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                                            if value_27.capacity != value_34:
                                                value_27.owner = object()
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
                                value_36 = local_t2p_l7281_afab7bdab2_6
                                value_37 = value_36 + 1.0
                                local_t2p_l7281_afab7bdab2_6 = value_37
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
                value_38 = local_t2p_l7280_0fc31aa055_5
                state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.value = value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_30d619922a(state, local_t2p_l7282_6e10849818_0, local_t2p_l7283_af4ad8eb8f_1) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_30d619922a"
    with state._heap.frame(state, (local_t2p_l7282_6e10849818_0, local_t2p_l7283_af4ad8eb8f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7282_6e10849818_0.get()
                value_4 = value_3 == ""
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l7282_6e10849818_0.get()
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(61.0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_7, value_8)
                    value_5 = value_9
                value_10 = value_5
                if not value_5:
                    value_11 = local_t2p_l7282_6e10849818_0.get()
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(0.0)
                    _stmt_stack[-1].append(value_13)
                    value_14 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_12, value_13)
                    value_10 = value_14
                value_15 = value_10
                if not value_10:
                    value_16 = local_t2p_l7283_af4ad8eb8f_1.get()
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(0.0)
                    _stmt_stack[-1].append(value_18)
                    value_19 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_17, value_18)
                    value_15 = value_19
                if value_15:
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
                value_20 = local_t2p_l7282_6e10849818_0.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l7284_54bf158d98_22 = value_22
                _roots.scopes[-1].append(local_t2p_l7284_54bf158d98_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l7284_54bf158d98_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7285_47d0a6143a_26 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_28 = local_t2p_l7285_47d0a6143a_26
                                    value_29 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = len(value_30.cells)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    value_33 = float(value_32)
                                    value_34 = value_28 < value_33
                                    value_35 = value_34
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_35:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_36 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l7285_47d0a6143a_26
                                        value_39 = value_38
                                        if math.isnan(value_39):
                                            value_39 = 0
                                        elif math.isinf(value_39):
                                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                        else:
                                            value_39 = int(value_39)
                                        value_40 = int(value_39) & ((1 << 64) - 1)
                                        if value_40 < 0 or value_40 >= len(value_37.cells):
                                            raise PortableFault(1, None)
                                        value_41 = value_37.cells[value_40].get()
                                        _stmt_stack[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                                        value_44 = local_t2p_l7282_6e10849818_0.get()
                                        value_45 = value_43 == value_44
                                        if value_45:
                                            def value_46():
                                                nonlocal local_t2p_l7285_47d0a6143a_26
                                                try:
                                                    value_47 = None
                                                    try:
                                                        value_49 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                                        if value_49 is None:
                                                            raise PortableFault(1, None)
                                                        value_50 = value_49.get()
                                                        value_51 = local_t2p_l7285_47d0a6143a_26
                                                        value_52 = value_51
                                                        if math.isnan(value_52):
                                                            value_52 = 0
                                                        elif math.isinf(value_52):
                                                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                        else:
                                                            value_52 = int(value_52)
                                                        value_53 = int(value_52) & ((1 << 64) - 1)
                                                        if value_53 < 0 or value_53 >= len(value_50.cells):
                                                            raise PortableFault(1, None)
                                                        value_54 = value_50.cells[value_53].get()
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        value_48 = value_55
                                                    except PortableFault as value_56:
                                                        value_47 = value_56
                                                        value_48 = None
                                                    value_57 = local_t2p_l7283_af4ad8eb8f_1.get()
                                                    if value_47 is not None:
                                                        raise value_47
                                                    value_48._cell(1).value = value_57
                                                finally:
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
                                            value_46()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_58 = local_t2p_l7285_47d0a6143a_26
                                        value_59 = value_58 + 1.0
                                        local_t2p_l7285_47d0a6143a_26 = value_59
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
                        value_60 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        with _roots.heap.scope_context:
                            try:
                                value_62 = local_t2p_l7282_6e10849818_0.get()
                                value_63 = local_t2p_l7283_af4ad8eb8f_1.get()
                                value_64 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_62, value_63, True, False, True)
                                local_t2p_l7286_dc2e2e7bf1_64 = _roots.bind(_Cell(value_64))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = _roots.keep(local_t2p_l7286_dc2e2e7bf1_64)
                            value_67 = value_66
                        value_68 = value_61.capacity
                        try:
                            value_61.cells.append(_Cell(value_67))
                            value_69 = len(value_61.cells)
                            value_61.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                            if value_61.capacity != value_68:
                                value_61.owner = object()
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l7282_6e10849818_0.get()
                                value_71 = _roots.keep(_host_process("environment", value_70, state._entry_mode, 1, "t2p: native environment lookup is unavailable"))
                                value_72 = _roots.keep(_Tuple([_Cell(value_71[0]), _Cell(value_71[1])]))
                                local_t2p_l7287_bba289ad9e_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l7287_bba289ad9e_72)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l7287_bba289ad9e_72
                                value_75 = value_74.cells[0].get()
                                value_76 = local_t2p_l7287_bba289ad9e_72
                                value_77 = value_76.cells[1].get()
                                value_78 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_75, value_77)
                                local_t2p_l7288_0455cc20a2_78 = _roots.bind(_Cell(value_78))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_80 = _roots.keep(local_t2p_l7288_0455cc20a2_78)
                            value_81 = value_80
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                        local_t2p_l7289_51163837d7_83 = value_83
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l7282_6e10849818_0.get()
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, value_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        with _roots.heap.scope_context:
                            try:
                                value_90 = local_t2p_l7282_6e10849818_0.get()
                                value_91 = local_t2p_l7283_af4ad8eb8f_1.get()
                                value_92 = local_t2p_l7289_51163837d7_83
                                value_93 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_90, value_91, True, True, value_92)
                                local_t2p_l7290_b962b48705_93 = _roots.bind(_Cell(value_93))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_95 = _roots.keep(local_t2p_l7290_b962b48705_93)
                            value_96 = value_95
                        value_97 = value_89.capacity
                        try:
                            value_89.cells.append(_Cell(value_96))
                            value_98 = len(value_89.cells)
                            value_89.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                            if value_89.capacity != value_97:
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

def fn_t2p_rt_host_process_ts_hostProcessEnviro_06322ac05b(state, local_t2p_l7291_e1b458a77f_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_06322ac05b"
    with state._heap.frame(state, (local_t2p_l7291_e1b458a77f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7291_e1b458a77f_0.get()
                value_3 = value_2 == ""
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l7291_e1b458a77f_0.get()
                    value_6 = _Cell(value_5)
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(61.0)
                    _stmt_stack[-1].append(value_7)
                    value_8 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_6, value_7)
                    value_4 = value_8
                value_9 = value_4
                if not value_4:
                    value_10 = local_t2p_l7291_e1b458a77f_0.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(0.0)
                    _stmt_stack[-1].append(value_12)
                    value_13 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_11, value_12)
                    value_9 = value_13
                if value_9:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7292_43bbb305ee_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l7292_43bbb305ee_13
                            value_16 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l7292_43bbb305ee_13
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
                                    local_t2p_l7293_f44740e96b_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_30 = local_t2p_l7293_f44740e96b_28.get()
                                    _stmt_stack[-1].append(value_30)
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                    value_33 = local_t2p_l7291_e1b458a77f_0.get()
                                    value_34 = value_32 == value_33
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l7292_43bbb305ee_13
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l7293_f44740e96b_28.get()
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                                if value_38:
                                                    try:
                                                        value_39 = None
                                                        try:
                                                            value_41 = local_t2p_l7293_f44740e96b_28.get()
                                                            if value_41 is None:
                                                                raise PortableFault(1, None)
                                                            value_42 = value_41.get()
                                                            value_40 = value_42
                                                        except PortableFault as value_43:
                                                            value_39 = value_43
                                                            value_40 = None
                                                        if value_39 is not None:
                                                            raise value_39
                                                        value_40._cell(2).value = False
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_44 = None
                                                        try:
                                                            value_46 = local_t2p_l7293_f44740e96b_28.get()
                                                            if value_46 is None:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.get()
                                                            value_45 = value_47
                                                        except PortableFault as value_48:
                                                            value_44 = value_48
                                                            value_45 = None
                                                        if value_44 is not None:
                                                            raise value_44
                                                        value_45._cell(1).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_49 = local_t2p_l7291_e1b458a77f_0.get()
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, value_50)
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(None)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_35()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l7292_43bbb305ee_13
                                value_53 = value_52 + 1.0
                                local_t2p_l7292_43bbb305ee_13 = value_53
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l7291_e1b458a77f_0.get()
                        value_55 = _roots.keep(_host_process("environment", value_54, state._entry_mode, 1, "t2p: native environment lookup is unavailable"))
                        value_56 = _roots.keep(_Tuple([_Cell(value_55[0]), _Cell(value_55[1])]))
                        local_t2p_l7294_83f6000f64_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l7294_83f6000f64_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = local_t2p_l7294_83f6000f64_56
                        value_59 = value_58.cells[0].get()
                        value_60 = local_t2p_l7294_83f6000f64_56
                        value_61 = value_60.cells[1].get()
                        value_62 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_59, value_61)
                        local_t2p_l7295_6a2dd1a181_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l7295_6a2dd1a181_62)
                    value_65 = value_64
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.get()
                        _stmt_stack[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _stmt_stack[-1].append(value_69)
                        with _roots.heap.scope_context:
                            try:
                                value_70 = local_t2p_l7291_e1b458a77f_0.get()
                                value_71 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_70, "", False, False, True)
                                local_t2p_l7296_53d8086625_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l7296_53d8086625_71)
                            value_74 = value_73
                        value_75 = value_69.capacity
                        try:
                            value_69.cells.append(_Cell(value_74))
                            value_76 = len(value_69.cells)
                            value_69.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                            if value_69.capacity != value_75:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("cwd", None, state._entry_mode, 1, "t2p: native working directory is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("platform", None, state._entry_mode, 1, "t2p: executing-provider platform is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostProcessMachin_31f9f12900(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessMachin_31f9f12900"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("machine", None, state._entry_mode, 1, "t2p: executing-provider instruction set is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostOperatingSyst_03b02fbb9c(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostOperatingSyst_03b02fbb9c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("os_release", None, state._entry_mode, 1, "t2p: executing-provider OS release is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e(state) -> float:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("pid", None, state._entry_mode, 1, "t2p: native process identity is unavailable"))
                value_2 = value_1
                value_3 = float(value_2)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("entry", None, state._entry_mode, 1, "t2p: artifact entry/import mode is not supported by this host"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostProcessExit_5_0ed1a6f1cf(state, local_t2p_l7297_2e2e60db0d_0):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessExit_5_0ed1a6f1cf"
    with state._heap.frame(state, (local_t2p_l7297_2e2e60db0d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7297_2e2e60db0d_0.get()
                        local_t2p_l7298_f634c51d3f_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_4 = local_t2p_l7298_f634c51d3f_2
                        value_5 = value_4
                        if math.isnan(value_5):
                            value_5 = 0
                        elif math.isinf(value_5):
                            value_5 = ((1 << 31) - 1) if value_5 > 0 else -(1 << 31)
                        else:
                            value_5 = int(value_5)
                        value_6 = int(value_5) & ((1 << 32) - 1)
                        if value_6 >= (1 << 31):
                            value_6 -= (1 << 32)
                        local_t2p_l7299_58485b41fb_6 = value_6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l7299_58485b41fb_6
                        value_9 = float(value_8)
                        value_10 = local_t2p_l7298_f634c51d3f_2
                        value_11 = value_9 != value_10
                        if value_11:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: host process exit requires an exact signed32 code")
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_12 = local_t2p_l7299_58485b41fb_6
                    raise _Exit(value_12)
                    value_13 = None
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

def fn_t2p_rt_host_process_ts_hostProcessFinish_4c502ab049(state) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessFinish_4c502ab049"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                state._native.finish()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostStdoutText_61_9aa02de85a(state, local_t2p_l7300_6668d7cdf5_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutText_61_9aa02de85a"
    with state._heap.frame(state, (local_t2p_l7300_6668d7cdf5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7300_6668d7cdf5_0.get()
                        local_t2p_l7301_189ad529ea_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l7301_189ad529ea_2
                        value_5 = local_t2p_l7301_189ad529ea_2
                        value_6 = _roots.keep(len(value_5.encode('utf-8')))
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = _roots.keep(value_4.encode('utf-8'))
                        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
                            raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                        value_9 = _roots.keep([])
                        for value_10 in range(0, 0 + value_7):
                            value_11 = _roots.keep(value_8[value_10])
                            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                            value_9.append(_Cell(int(value_11)))
                        value_12 = _roots.keep(_Vector(value_9, len(value_9)))
                        value_13 = _roots.keep(bytes(cell.get() for cell in value_12.cells))
                        if value_13:
                            try:
                                sys.stdout.flush()
                                value_14 = _roots.keep(sys.stdout.buffer.fileno())
                                value_15 = 0
                                while value_15 < len(value_13):
                                    value_16 = _roots.keep(os.write(value_14, value_13[value_15:]))
                                    if value_16 is None or value_16 <= 0:
                                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                                    value_15 += value_16
                            except (OSError, AttributeError, ValueError):
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = None
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3(state, local_t2p_l7302_0e9ff3769c_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3"
    with state._heap.frame(state, (local_t2p_l7302_0e9ff3769c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7302_0e9ff3769c_0.get()
                        local_t2p_l7303_74f98c17ce_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l7303_74f98c17ce_2
                        value_5 = local_t2p_l7303_74f98c17ce_2
                        value_6 = _roots.keep(len(value_5.encode('utf-8')))
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = _roots.keep(value_4.encode('utf-8'))
                        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
                            raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                        value_9 = _roots.keep([])
                        for value_10 in range(0, 0 + value_7):
                            value_11 = _roots.keep(value_8[value_10])
                            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                            value_9.append(_Cell(int(value_11)))
                        value_12 = _roots.keep(_Vector(value_9, len(value_9)))
                        value_13 = _roots.keep(bytes(cell.get() for cell in value_12.cells))
                        if value_13:
                            try:
                                sys.stderr.flush()
                                value_14 = _roots.keep(sys.stderr.buffer.fileno())
                                value_15 = 0
                                while value_15 < len(value_13):
                                    value_16 = _roots.keep(os.write(value_14, value_13[value_15:]))
                                    if value_16 is None or value_16 <= 0:
                                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                                    value_15 += value_16
                            except (OSError, AttributeError, ValueError):
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = None
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostStdoutIsTermi_c0ff242a4f(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutIsTermi_c0ff242a4f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("terminal", 1, state._entry_mode, 1, "t2p: native standard-stream terminal query is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostStdoutIsPipe__07a66b231b(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutIsPipe__07a66b231b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("pipe", 1, state._entry_mode, 1, "t2p: native standard-stream type query is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostStdoutBytes_6_c92135afd5(state, local_t2p_l7304_a0af73dd80_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutBytes_6_c92135afd5"
    with state._heap.frame(state, (local_t2p_l7304_a0af73dd80_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7304_a0af73dd80_0.get()
                        local_t2p_l7305_4e34bc9974_2 = value_2
                        _roots.scopes[-1].append(local_t2p_l7305_4e34bc9974_2)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l7305_4e34bc9974_2
                        if value_4 is None:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l7305_4e34bc9974_2
                        if value_6 is None:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = len(value_7.cells)
                        value_9 = int(value_8) & ((1 << 64) - 1)
                        if 0 < 0 or value_9 < 0 or 0 > len(value_5.cells) or value_9 > len(value_5.cells) - 0:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_10 = _roots.keep([])
                        for value_11 in range(0, 0 + value_9):
                            value_12 = _roots.keep(value_5.cells[value_11].get())
                            if not (0 <= value_12 <= 255) or value_12 % 1 != 0:
                                raise PortableFault(1, "t2p: native standard-stream output requires octets")
                            value_10.append(_Cell(int(value_12)))
                        value_13 = _roots.keep(_Vector(value_10, len(value_10)))
                        value_14 = _roots.keep(bytes(cell.get() for cell in value_13.cells))
                        if value_14:
                            try:
                                sys.stdout.flush()
                                value_15 = _roots.keep(sys.stdout.buffer.fileno())
                                value_16 = 0
                                while value_16 < len(value_14):
                                    value_17 = _roots.keep(os.write(value_15, value_14[value_16:]))
                                    if value_17 is None or value_17 <= 0:
                                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                                    value_16 += value_17
                            except (OSError, AttributeError, ValueError):
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = None
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostStderrBytes_6_e659dc1ba8(state, local_t2p_l7306_9980376a8d_0) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrBytes_6_e659dc1ba8"
    with state._heap.frame(state, (local_t2p_l7306_9980376a8d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7306_9980376a8d_0.get()
                        local_t2p_l7307_71721f9ba3_2 = value_2
                        _roots.scopes[-1].append(local_t2p_l7307_71721f9ba3_2)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l7307_71721f9ba3_2
                        if value_4 is None:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l7307_71721f9ba3_2
                        if value_6 is None:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = len(value_7.cells)
                        value_9 = int(value_8) & ((1 << 64) - 1)
                        if 0 < 0 or value_9 < 0 or 0 > len(value_5.cells) or value_9 > len(value_5.cells) - 0:
                            raise PortableFault(1, "t2p: native standard-stream output requires octets")
                        value_10 = _roots.keep([])
                        for value_11 in range(0, 0 + value_9):
                            value_12 = _roots.keep(value_5.cells[value_11].get())
                            if not (0 <= value_12 <= 255) or value_12 % 1 != 0:
                                raise PortableFault(1, "t2p: native standard-stream output requires octets")
                            value_10.append(_Cell(int(value_12)))
                        value_13 = _roots.keep(_Vector(value_10, len(value_10)))
                        value_14 = _roots.keep(bytes(cell.get() for cell in value_13.cells))
                        if value_14:
                            try:
                                sys.stderr.flush()
                                value_15 = _roots.keep(sys.stderr.buffer.fileno())
                                value_16 = 0
                                while value_16 < len(value_14):
                                    value_17 = _roots.keep(os.write(value_15, value_14[value_16:]))
                                    if value_17 is None or value_17 <= 0:
                                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                                    value_16 += value_17
                            except (OSError, AttributeError, ValueError):
                                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = None
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_host_process_ts_hostStderrIsPipe__778b974eed(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrIsPipe__778b974eed"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("pipe", 2, state._entry_mode, 1, "t2p: native standard-stream type query is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostStderrIsTermi_b671fa432a(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrIsTermi_b671fa432a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_host_process("terminal", 2, state._entry_mode, 1, "t2p: native standard-stream terminal query is unavailable"))
                value_2 = value_1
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

def fn_t2p_rt_host_process_ts_hostLaunchEnviron_6494e26da8(state, local_t2p_l7308_4eec0c69f5_0):
    "Generated function: fn_t2p_rt_host_process_ts_hostLaunchEnviron_6494e26da8"
    with state._heap.frame(state, (local_t2p_l7308_4eec0c69f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l7308_4eec0c69f5_0.get()
                        value_3 = _roots.keep(_host_process("environment", value_2, state._entry_mode, 1, "t2p: native environment lookup is unavailable"))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1])]))
                        local_t2p_l7309_f4b5666c0a_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l7309_f4b5666c0a_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = local_t2p_l7309_f4b5666c0a_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l7309_f4b5666c0a_4
                        value_9 = value_8.cells[1].get()
                        value_10 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_7, value_9)
                        local_t2p_l7310_80526497f5_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l7310_80526497f5_10)
                    value_13 = value_12
                _roots.operands[0].append(value_13)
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

def fn_t2p_rt_host_process_ts_environmentChange_3e7a538461(state):
    "Generated function: fn_t2p_rt_host_process_ts_environmentChange_3e7a538461"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71392_28fd8fdc71_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71392_28fd8fdc71_1)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_process_ts_t2p_u7432705f7274_0b1f814a75(state):
    "Generated function: fn_t2p_rt_host_process_ts_t2p_u7432705f7274_0b1f814a75"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_host_process_ts_environmentChange_3e7a538461(state)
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
