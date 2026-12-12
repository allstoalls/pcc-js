# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_charAt_25255____70954c752d(state, local_t2p_l7490_98939331e7_0, local_t2p_l7491_aef85b8347_1, local_t2p_l7492_fd076d68ba_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_charAt_25255____70954c752d"
    with state._heap.frame(state, (local_t2p_l7490_98939331e7_0, local_t2p_l7491_aef85b8347_1, local_t2p_l7492_fd076d68ba_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l7490_98939331e7_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l7491_aef85b8347_1.get()
                value_7 = value_6
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_9 = value_5.cells[value_8].get()
                local_t2p_l7493_180d1b6a12_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7492_fd076d68ba_2.get()
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l7493_180d1b6a12_9
                    value_14 = value_13 >= 55296.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l7493_180d1b6a12_9
                    value_17 = value_16 <= 56319.0
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l7491_aef85b8347_1.get()
                    value_20 = value_19 + 1.0
                    value_21 = local_t2p_l7490_98939331e7_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_20 < value_25
                    value_18 = value_26
                if value_18:
                    try:
                        value_27 = local_t2p_l7490_98939331e7_0.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = local_t2p_l7491_aef85b8347_1.get()
                        value_30 = value_29 + 1.0
                        value_31 = value_30
                        if math.isnan(value_31):
                            value_31 = 0
                        elif math.isinf(value_31):
                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                        else:
                            value_31 = int(value_31)
                        value_32 = int(value_31) & ((1 << 64) - 1)
                        if value_32 < 0 or value_32 >= len(value_28.cells):
                            raise PortableFault(1, None)
                        value_33 = value_28.cells[value_32].get()
                        local_t2p_l7494_f48ad28920_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l7494_f48ad28920_33
                        value_36 = value_35 >= 56320.0
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l7494_f48ad28920_33
                            value_39 = value_38 <= 57343.0
                            value_37 = value_39
                        if value_37:
                            try:
                                value_40 = local_t2p_l7493_180d1b6a12_9
                                value_41 = value_40 - 55296.0
                                value_42 = value_41 * 1024.0
                                value_43 = local_t2p_l7494_f48ad28920_33
                                value_44 = value_43 - 56320.0
                                value_45 = value_42 + value_44
                                value_46 = value_45 + 65536.0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l7493_180d1b6a12_9
                return value_47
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2 = False
def fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2, unit_5a6dc32cde16, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("exec")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_regexp_ts_builtinExec_39724____41b817384d.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729 = False
def fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.match]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0, invoke, clone, state._function_code(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35 = False
def fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57730_done___in_4d65835f35 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_57730____8d6b0c65e2(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_top_57055_done___in_513e88ce50(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_57582_done___in_e02ab79b5c(state)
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
