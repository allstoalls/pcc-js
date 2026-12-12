# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f = False
def fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, local_t2p_l7304_a0af73dd80_0):
    "Generated function: fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f"
    global _linked_fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f, unit_4f482208d373, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f = True
    with state._heap.frame(state, (local_t2p_l7304_a0af73dd80_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l7304_a0af73dd80_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_6532____b234da7740(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _roots.keep(_Vector([value_5], 1))
                        local_t2p_l7305_4e34bc9974_6 = _roots.bind(_Cell(value_6))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7305_4e34bc9974_6)
                    value_9 = value_8
                local_t2p_l7306_9980376a8d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7306_9980376a8d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l7304_a0af73dd80_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(124.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_12, value_13)
                        value_15 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l7306_9980376a8d_9
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l7304_a0af73dd80_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_6532____b234da7740(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = value_17.capacity
                            try:
                                value_17.cells.append(_Cell(value_20))
                                value_22 = len(value_17.cells)
                                value_17.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                                if value_17.capacity != value_21:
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
                value_23 = local_t2p_l7306_9980376a8d_9
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = local_t2p_l7306_9980376a8d_9
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_29 - 1.0
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_33 = value_24.cells[value_32].get()
                local_t2p_l7307_71721f9ba3_33 = _roots.bind(_Cell(value_33))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_35 = local_t2p_l7306_9980376a8d_9
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = len(value_36.cells)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    value_39 = float(value_38)
                    value_40 = value_39 - 2.0
                    local_t2p_l7308_4eec0c69f5_40 = value_40
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l7308_4eec0c69f5_40
                            value_43 = value_42 >= 0.0
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l7306_9980376a8d_9
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = local_t2p_l7308_4eec0c69f5_40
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
                                    local_t2p_l7309_f4b5666c0a_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l7309_f4b5666c0a_50)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_52 = _Cell(4.0)
                                            value_53 = _Cell(3.0)
                                            value_54 = local_t2p_l7309_f4b5666c0a_50
                                            if value_54 is None:
                                                raise PortableFault(1, None)
                                            value_55 = value_54.get()
                                            value_56 = len(value_55.cells)
                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                            value_58 = float(value_57)
                                            value_59 = 3.0 + value_58
                                            value_60 = value_59 + 2.0
                                            value_61 = _Cell(value_60)
                                            value_62 = _Vector([value_52, value_53, value_61], 3)
                                            local_t2p_l7310_80526497f5_62 = _roots.bind(_Cell(value_62))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_64 = _roots.keep(local_t2p_l7310_80526497f5_62)
                                        value_65 = value_64
                                    local_t2p_l7311_b2c85c1bc9_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l7311_b2c85c1bc9_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l7311_b2c85c1bc9_65
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l7309_f4b5666c0a_50
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_68, value_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l7311_b2c85c1bc9_65
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = value_73.capacity
                                    try:
                                        value_73.cells.append(_Cell(5.0))
                                        value_75 = len(value_73.cells)
                                        value_73.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                        if value_73.capacity != value_74:
                                            value_73.owner = object()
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
                                    value_76 = local_t2p_l7311_b2c85c1bc9_65
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l7307_71721f9ba3_33.get()
                                    _stmt_stack[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = len(value_79.cells)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    value_82 = float(value_81)
                                    value_83 = 2.0 + value_82
                                    value_84 = value_77.capacity
                                    try:
                                        value_77.cells.append(_Cell(value_83))
                                        value_85 = len(value_77.cells)
                                        value_77.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                        if value_77.capacity != value_84:
                                            value_77.owner = object()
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
                                    value_86 = local_t2p_l7311_b2c85c1bc9_65
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l7307_71721f9ba3_33.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_87, value_89)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_91 = local_t2p_l7311_b2c85c1bc9_65
                                    local_t2p_l7307_71721f9ba3_33.value = value_91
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
                                value_92 = local_t2p_l7308_4eec0c69f5_40
                                value_93 = value_92 - 1.0
                                local_t2p_l7308_4eec0c69f5_40 = value_93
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
                value_94 = local_t2p_l7307_71721f9ba3_33.get()
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda = False
def fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda(state, local_t2p_l7614_85a8fbf879_0, local_t2p_l7615_b9bbc6f955_1):
    "Generated function: fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda"
    global _linked_fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda, unit_51fda80c043a, unit_73e301235121, unit_881de94e997a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda = True
    with state._heap.frame(state, (local_t2p_l7614_85a8fbf879_0, local_t2p_l7615_b9bbc6f955_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7614_85a8fbf879_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_881de94e997a.fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7616_503672450b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7616_503672450b_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7614_85a8fbf879_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("g")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_hasFlag_35174____3197afb69e(state, value_11, value_12)
                local_t2p_l7617_ff64fe8ec5_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7614_85a8fbf879_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("y")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_hasFlag_35174____3197afb69e(state, value_17, value_18)
                local_t2p_l7618_8c1d7139c7_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l7614_85a8fbf879_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_26)
                local_t2p_l7619_dcf1aa620a_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7617_ff64fe8ec5_13
                value_30 = not (value_29)
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l7618_8c1d7139c7_19
                    value_33 = not (value_32)
                    value_31 = value_33
                if value_31:
                    try:
                        local_t2p_l7619_dcf1aa620a_27 = 0.0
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
                    try:
                        value_34 = local_t2p_l7615_b9bbc6f955_1.get()
                        value_35 = value_34.encode('utf-16-le')
                        def value_36(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_37 = value_36(value_35)
                        local_t2p_l7620_30387fcadc_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l7620_30387fcadc_37)
                    value_40 = value_39
                local_t2p_l7621_15c0a8f770_40 = value_40
                _roots.scopes[-1].append(local_t2p_l7621_15c0a8f770_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l7616_503672450b_7
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l7619_dcf1aa620a_27
                    value_47 = value_46 > 0.0
                    value_45 = value_47
                value_48 = value_45
                if value_45:
                    value_49 = local_t2p_l7619_dcf1aa620a_27
                    value_50 = local_t2p_l7621_15c0a8f770_40
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = len(value_51.cells)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    value_54 = float(value_53)
                    value_55 = value_49 < value_54
                    value_48 = value_55
                value_56 = value_48
                if value_48:
                    value_57 = local_t2p_l7621_15c0a8f770_40
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l7619_dcf1aa620a_27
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
                    value_63 = value_62 >= 56320.0
                    value_56 = value_63
                value_64 = value_56
                if value_56:
                    value_65 = local_t2p_l7621_15c0a8f770_40
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l7619_dcf1aa620a_27
                    value_68 = value_67
                    if math.isnan(value_68):
                        value_68 = 0
                    elif math.isinf(value_68):
                        value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                    else:
                        value_68 = int(value_68)
                    value_69 = int(value_68) & ((1 << 64) - 1)
                    if value_69 < 0 or value_69 >= len(value_66.cells):
                        raise PortableFault(1, None)
                    value_70 = value_66.cells[value_69].get()
                    value_71 = value_70 <= 57343.0
                    value_64 = value_71
                value_72 = value_64
                if value_64:
                    value_73 = local_t2p_l7621_15c0a8f770_40
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l7619_dcf1aa620a_27
                    value_76 = value_75 - 1.0
                    value_77 = value_76
                    if math.isnan(value_77):
                        value_77 = 0
                    elif math.isinf(value_77):
                        value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                    else:
                        value_77 = int(value_77)
                    value_78 = int(value_77) & ((1 << 64) - 1)
                    if value_78 < 0 or value_78 >= len(value_74.cells):
                        raise PortableFault(1, None)
                    value_79 = value_74.cells[value_78].get()
                    value_80 = value_79 >= 55296.0
                    value_72 = value_80
                value_81 = value_72
                if value_72:
                    value_82 = local_t2p_l7621_15c0a8f770_40
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l7619_dcf1aa620a_27
                    value_85 = value_84 - 1.0
                    value_86 = value_85
                    if math.isnan(value_86):
                        value_86 = 0
                    elif math.isinf(value_86):
                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                    else:
                        value_86 = int(value_86)
                    value_87 = int(value_86) & ((1 << 64) - 1)
                    if value_87 < 0 or value_87 >= len(value_83.cells):
                        raise PortableFault(1, None)
                    value_88 = value_83.cells[value_87].get()
                    value_89 = value_88 <= 56319.0
                    value_81 = value_89
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l7618_8c1d7139c7_19
                        value_91 = not (value_90)
                        if value_91:
                            _stmt_stack.append([])
                            try:
                                value_92 = _Cell("t2p: Unicode global lastIndex inside a surrogate pair needs the native search-start profile")
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_92)
                                _stmt_stack[-1].append(value_93)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_94 = _Vector([], 0)
                                        local_t2p_l7622_93345c5db6_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_96 = _roots.keep(local_t2p_l7622_93345c5db6_94)
                                    value_97 = value_96
                                _roots.operands[0].append(value_97)
                                return value_97
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l7619_dcf1aa620a_27
                        value_99 = value_98 - 1.0
                        local_t2p_l7619_dcf1aa620a_27 = value_99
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
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l7623_5cea46b4db_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l7623_5cea46b4db_100)
                    value_103 = value_102
                local_t2p_l7624_188405bfa2_103 = _roots.bind(_Cell(value_103))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_105 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_105:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l7619_dcf1aa620a_27
                                value_107 = local_t2p_l7621_15c0a8f770_40
                                if value_107 is None:
                                    raise PortableFault(1, None)
                                value_108 = value_107.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = len(value_108.cells)
                                value_110 = int(value_109) & ((1 << 64) - 1)
                                value_111 = float(value_110)
                                value_112 = value_106 > value_111
                                if value_112:
                                    with _roots.heap.statement_context:
                                        value_113 = local_t2p_l7617_ff64fe8ec5_13
                                        value_114 = value_113
                                        if not value_113:
                                            value_115 = local_t2p_l7618_8c1d7139c7_19
                                            value_114 = value_115
                                        if value_114:
                                            def value_116():
                                                nonlocal local_t2p_l7617_ff64fe8ec5_13, local_t2p_l7618_8c1d7139c7_19, local_t2p_l7619_dcf1aa620a_27
                                                with _roots.heap.statement_context:
                                                    value_117 = local_t2p_l7614_85a8fbf879_0.get()
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell("lastIndex")
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = 0.0
                                                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_121,))
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_119, value_120, value_123)
                                            value_116()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_125():
                                            nonlocal local_t2p_l7617_ff64fe8ec5_13, local_t2p_l7618_8c1d7139c7_19, local_t2p_l7619_dcf1aa620a_27
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_126 = _Vector([], 0)
                                                    local_t2p_l7625_3e7bdcfa9f_126 = _roots.bind(_Cell(value_126))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_128 = _roots.keep(local_t2p_l7625_3e7bdcfa9f_126)
                                                value_129 = value_128
                                            return value_129
                                        value_130 = _roots.keep(value_125())
                                        _roots.operands[0].append(value_130)
                                        return value_130
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l7616_503672450b_7
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l7621_15c0a8f770_40
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l7619_dcf1aa620a_27
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d(state, value_132, value_134, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l7624_188405bfa2_103.value = value_137
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_138 = local_t2p_l7624_188405bfa2_103.get()
                                _stmt_stack[-1].append(value_138)
                                if value_138 is None:
                                    raise PortableFault(1, None)
                                value_139 = value_138.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = len(value_139.cells)
                                value_141 = int(value_140) & ((1 << 64) - 1)
                                value_142 = float(value_141)
                                value_143 = value_142 > 0.0
                                if value_143:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_144 = local_t2p_l7618_8c1d7139c7_19
                                if value_144:
                                    with _roots.heap.statement_context:
                                        value_145 = local_t2p_l7614_85a8fbf879_0.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell("lastIndex")
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = 0.0
                                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_149,))
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_147, value_148, value_151)
                                    with _roots.heap.statement_context:
                                        def value_153():
                                            nonlocal local_t2p_l7617_ff64fe8ec5_13, local_t2p_l7618_8c1d7139c7_19, local_t2p_l7619_dcf1aa620a_27
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_154 = _Vector([], 0)
                                                    local_t2p_l7626_b28a2a82d6_154 = _roots.bind(_Cell(value_154))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_156 = _roots.keep(local_t2p_l7626_b28a2a82d6_154)
                                                value_157 = value_156
                                            return value_157
                                        value_158 = _roots.keep(value_153())
                                        _roots.operands[0].append(value_158)
                                        return value_158
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l7619_dcf1aa620a_27
                                value_160 = local_t2p_l7619_dcf1aa620a_27
                                value_161 = local_t2p_l7621_15c0a8f770_40
                                if value_161 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_161.get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = len(value_162.cells)
                                value_164 = int(value_163) & ((1 << 64) - 1)
                                value_165 = float(value_164)
                                value_166 = value_160 < value_165
                                value_167 = value_166
                                if value_166:
                                    value_168 = local_t2p_l7616_503672450b_7
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = (value_169._fields[3].get() if value_169._addressed & (1 << 3) else value_169._fields[3])
                                    value_167 = value_170
                                if value_167:
                                    value_172 = local_t2p_l7621_15c0a8f770_40
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = local_t2p_l7619_dcf1aa620a_27
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(True)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_881de94e997a.fn_t2p_rt_regexp_ts_widthAt_25835____127504e216(state, value_173, value_175, value_176)
                                    value_171 = value_177
                                else:
                                    value_171 = 1.0
                                value_178 = value_159 + value_171
                                local_t2p_l7619_dcf1aa620a_27 = value_178
                            except (_Return, _Thrown) as _stmt_error:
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
                value_179 = local_t2p_l7617_ff64fe8ec5_13
                value_180 = value_179
                if not value_179:
                    value_181 = local_t2p_l7618_8c1d7139c7_19
                    value_180 = value_181
                if value_180:
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l7614_85a8fbf879_0.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l7624_188405bfa2_103.get()
                        _stmt_stack[-1].append(value_186)
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = 1.0
                        if math.isnan(value_188):
                            value_188 = 0
                        elif math.isinf(value_188):
                            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                        else:
                            value_188 = int(value_188)
                        value_189 = int(value_188) & ((1 << 64) - 1)
                        if value_189 < 0 or value_189 >= len(value_187.cells):
                            raise PortableFault(1, None)
                        value_190 = value_187.cells[value_189].get()
                        value_191 = value_190
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_184, value_185, value_193)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_195 = local_t2p_l7624_188405bfa2_103.get()
                _roots.operands[0].append(value_195)
                return value_195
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0 = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0(state, local_t2p_l7663_a0677765db_0, local_t2p_l7664_21a63f2502_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0, unit_51fda80c043a, unit_5229676a188f, unit_8bbb157562b1, unit_9770eb13ba5c, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0 = True
    with state._heap.frame(state, (local_t2p_l7663_a0677765db_0, local_t2p_l7664_21a63f2502_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7664_21a63f2502_1.get()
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
                    value_10 = local_t2p_l7664_21a63f2502_1.get()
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
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                local_t2p_l7665_c8437ee14f_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7663_a0677765db_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("global")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_25)
                value_27 = not (value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l7663_a0677765db_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l7665_c8437ee14f_18
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_30, value_32)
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
                value_34 = local_t2p_l7663_a0677765db_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("unicode")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l7663_a0677765db_0.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell("unicodeSets")
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_44, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_47)
                    value_41 = value_48
                local_t2p_l7666_ff7b8e58fb_48 = value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l7663_a0677765db_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_53)
                value_54 = 0.0
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_52, value_53, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l7665_c8437ee14f_18
                        value_59 = value_58.encode('utf-16-le')
                        def value_60(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_61 = value_60(value_59)
                        local_t2p_l7667_f6d3dba2b0_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l7667_f6d3dba2b0_61)
                    value_64 = value_63
                local_t2p_l7668_5093ed54f3_64 = _roots.bind(_Cell(value_64))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_66 = _Vector([], 0)
                        local_t2p_l7669_f9c0c80355_66 = _roots.bind(_Cell(value_66))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l7669_f9c0c80355_66)
                    value_69 = value_68
                local_t2p_l7670_f60ce33c0e_69 = _roots.bind(_Cell(value_69))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_71 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_71:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l7663_a0677765db_0.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l7665_c8437ee14f_18
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_74, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l7671_067c6c8100_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l7671_067c6c8100_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l7671_067c6c8100_77
                                    value_80 = _storage._read_tag_37f69ecb266d05(value_79, _roots.operands[-1])
                                    value_81 = value_80 == 1
                                    if value_81:
                                        def value_82():
                                            nonlocal local_t2p_l7665_c8437ee14f_18, local_t2p_l7666_ff7b8e58fb_48
                                            with _roots.heap.statement_context:
                                                value_83 = local_t2p_l7670_f60ce33c0e_69.get()
                                                _stmt_stack[-1].append(value_83)
                                                if value_83 is None:
                                                    raise PortableFault(1, None)
                                                value_84 = value_83.get()
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = len(value_84.cells)
                                                value_86 = int(value_85) & ((1 << 64) - 1)
                                                value_87 = float(value_86)
                                                value_88 = value_87 == 0.0
                                                if value_88:
                                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                                    _stmt_stack[-1].append(value_90)
                                                    value_89 = value_90
                                                else:
                                                    value_91 = local_t2p_l7670_f60ce33c0e_69.get()
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_89 = value_93
                                                _roots.operands[0].append(value_89)
                                                return (value_89,)
                                        _forwarded = value_82()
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
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l7671_067c6c8100_77
                                    value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375(state, value_96)
                                    local_t2p_l7672_f3b63d07c5_97 = value_97
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l7670_f60ce33c0e_69.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l7672_f3b63d07c5_97
                                    value_102 = value_101
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_102,))
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = value_100.capacity
                                    try:
                                        value_100.cells.append(_Cell(value_103))
                                        value_105 = len(value_100.cells)
                                        value_100.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                        if value_100.capacity != value_104:
                                            value_100.owner = object()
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
                                    value_106 = local_t2p_l7672_f3b63d07c5_97
                                    value_107 = value_106 == ""
                                    if value_107:
                                        def value_108():
                                            nonlocal local_t2p_l7665_c8437ee14f_18, local_t2p_l7666_ff7b8e58fb_48, local_t2p_l7672_f3b63d07c5_97
                                            with _roots.heap.statement_context:
                                                value_109 = local_t2p_l7663_a0677765db_0.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = local_t2p_l7668_5093ed54f3_64.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = local_t2p_l7663_a0677765db_0.get()
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _Cell(value_116)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_117, value_118)
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _Cell(value_119)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_120)
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = local_t2p_l7666_ff7b8e58fb_48
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = unit_5229676a188f.fn_t2p_rt_regexp_ts_advance_40919____fdad6bc0e0(state, value_114, value_122, value_124)
                                                value_126 = value_125
                                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_126,))
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_111, value_112, value_128)
                                        value_108()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad = False
def fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad(state, local_t2p_l7782_e62430c08d_0, local_t2p_l7783_4fdcbf1310_1):
    "Generated function: fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad"
    global _linked_fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad, unit_4f482208d373, unit_5a6dc32cde16, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getSource_51739____a2bf32ccad = True
    with state._heap.frame(state, (local_t2p_l7782_e62430c08d_0, local_t2p_l7783_4fdcbf1310_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7782_e62430c08d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l7782_e62430c08d_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _reference_identity(value_8) == _reference_identity(value_9)
                    value_6 = value_10
                if value_6:
                    try:
                        value_11 = "(?:)"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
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
                value_13 = local_t2p_l7782_e62430c08d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4f482208d373.fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637 = False
def fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637, unit_5a6dc32cde16, unit_881de94e997a, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637 = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toString")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5 = False
def fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56023____ee0559b2f5 = True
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
                value_3 = _Cell("flags")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get flags")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973, invoke, clone, state._function_code(unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_getFlags_51960____c8da09e973), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25 = False
def fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56536____ca9341ec25 = True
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
                value_3 = _Cell("dotAll")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get dotAll")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("s")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c = False
def fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c, unit_5a6dc32cde16, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("RegExpStringIterator.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f = False
def fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_56792____105cfb6226(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_56023_done___in_40fa718ea9(state)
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
