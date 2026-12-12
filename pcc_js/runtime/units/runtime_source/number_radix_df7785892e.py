# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3(state, local_t2p_l7_cf2c831fd4_0) -> float:
    "Generated function: fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3"
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l7_cf2c831fd4_0.get()
                local_t2p_l8_73d7c64049_2 = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9_48b1474cb7_3 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l8_73d7c64049_2
                        value_6 = value_5 >= 2.0
                        value_7 = value_6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_7:
                        break
                    try:
                        try:
                            value_8 = local_t2p_l8_73d7c64049_2
                            if 2.0 == 0.0:
                                value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                            else:
                                value_9 = value_8 / 2.0
                            local_t2p_l8_73d7c64049_2 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_10 = local_t2p_l9_48b1474cb7_3
                            value_11 = value_10 * 2.0
                            local_t2p_l9_48b1474cb7_3 = value_11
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
                while True:
                    try:
                        value_12 = local_t2p_l8_73d7c64049_2
                        value_13 = value_12 < 1.0
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        try:
                            value_15 = local_t2p_l8_73d7c64049_2
                            value_16 = value_15 * 2.0
                            local_t2p_l8_73d7c64049_2 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_17 = local_t2p_l9_48b1474cb7_3
                            if 2.0 == 0.0:
                                value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                            else:
                                value_18 = value_17 / 2.0
                            local_t2p_l9_48b1474cb7_3 = value_18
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
                value_19 = local_t2p_l9_48b1474cb7_3
                if 9007199254740992.0 == 0.0:
                    value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 9007199254740992.0))
                else:
                    value_20 = value_19 / 9007199254740992.0
                local_t2p_l10_bfb1783f2d_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l10_bfb1783f2d_20
                value_23 = value_22 == 0.0
                if value_23:
                    value_25 = state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c.get()
                    value_24 = value_25
                else:
                    value_26 = local_t2p_l10_bfb1783f2d_20
                    value_24 = value_26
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

def fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1) -> str:
    "Generated function: fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3"
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l12_ce5cecb714_1.get()
                value_4 = value_3 < 2.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l12_ce5cecb714_1.get()
                    value_7 = value_6 > 36.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l12_ce5cecb714_1.get()
                    if 1.0 == 0.0:
                        value_10 = float('nan')
                    else:
                        try:
                            value_10 = math.fmod(value_9, 1.0)
                        except ValueError:
                            value_10 = float('nan')
                    value_11 = value_10 != 0.0
                    value_8 = value_11
                if value_8:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: invalid internal radix")
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l11_3de17e38ad_0.get()
                value_13 = local_t2p_l11_3de17e38ad_0.get()
                value_14 = value_12 != value_13
                if value_14:
                    try:
                        return "NaN"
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
                value_15 = local_t2p_l11_3de17e38ad_0.get()
                if 0.0 == 0.0:
                    value_16 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_16 = 1.0 / 0.0
                value_17 = value_15 == value_16
                if value_17:
                    try:
                        return "Infinity"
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
                value_18 = local_t2p_l11_3de17e38ad_0.get()
                value_19 = -(1.0)
                if 0.0 == 0.0:
                    value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 0.0))
                else:
                    value_20 = value_19 / 0.0
                value_21 = value_18 == value_20
                if value_21:
                    try:
                        return "-Infinity"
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
                value_22 = local_t2p_l11_3de17e38ad_0.get()
                value_23 = value_22 == 0.0
                if value_23:
                    try:
                        return "0"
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
                value_24 = local_t2p_l11_3de17e38ad_0.get()
                value_25 = value_24 < 0.0
                local_t2p_l13_7c5e0b83ce_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13_7c5e0b83ce_25
                if value_27:
                    value_29 = local_t2p_l11_3de17e38ad_0.get()
                    value_30 = -(value_29)
                    value_28 = value_30
                else:
                    value_31 = local_t2p_l11_3de17e38ad_0.get()
                    value_28 = value_31
                local_t2p_l14_1e0578a88a_31 = value_28
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l14_1e0578a88a_31
                value_34 = local_t2p_l14_1e0578a88a_31
                if 1.0 == 0.0:
                    value_35 = float('nan')
                else:
                    try:
                        value_35 = math.fmod(value_34, 1.0)
                    except ValueError:
                        value_35 = float('nan')
                value_36 = value_33 - value_35
                local_t2p_l15_c11a0aeb31_36 = value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = local_t2p_l14_1e0578a88a_31
                value_39 = local_t2p_l15_c11a0aeb31_36
                value_40 = value_38 - value_39
                local_t2p_l16_0ee134e0ea_40 = value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l14_1e0578a88a_31
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3(state, value_43)
                local_t2p_l17_abcbcd630c_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l18_8601e4b9fd_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l18_8601e4b9fd_46)
                    value_49 = value_48
                local_t2p_l19_4c1a73dcb3_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l16_0ee134e0ea_40
                value_52 = local_t2p_l17_abcbcd630c_44
                value_53 = value_51 >= value_52
                if value_53:
                    with _roots.heap.statement_context:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_54 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_54:
                                    break
                                try:
                                    try:
                                        value_55 = local_t2p_l16_0ee134e0ea_40
                                        value_56 = local_t2p_l12_ce5cecb714_1.get()
                                        value_57 = value_55 * value_56
                                        local_t2p_l16_0ee134e0ea_40 = value_57
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_58 = local_t2p_l17_abcbcd630c_44
                                        value_59 = local_t2p_l12_ce5cecb714_1.get()
                                        value_60 = value_58 * value_59
                                        local_t2p_l17_abcbcd630c_44 = value_60
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_61 = local_t2p_l16_0ee134e0ea_40
                                        value_62 = local_t2p_l16_0ee134e0ea_40
                                        if 1.0 == 0.0:
                                            value_63 = float('nan')
                                        else:
                                            try:
                                                value_63 = math.fmod(value_62, 1.0)
                                            except ValueError:
                                                value_63 = float('nan')
                                        value_64 = value_61 - value_63
                                        local_t2p_l20_414de710bd_64 = value_64
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l19_4c1a73dcb3_49.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l20_414de710bd_64
                                        value_69 = value_67.capacity
                                        try:
                                            value_67.cells.append(_Cell(value_68))
                                            value_70 = len(value_67.cells)
                                            value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                            if value_67.capacity != value_69:
                                                value_67.owner = object()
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
                                        value_71 = local_t2p_l16_0ee134e0ea_40
                                        value_72 = local_t2p_l20_414de710bd_64
                                        value_73 = value_71 - value_72
                                        local_t2p_l16_0ee134e0ea_40 = value_73
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l16_0ee134e0ea_40
                                        value_75 = value_74 > 0.5
                                        value_76 = value_75
                                        if not value_75:
                                            value_77 = local_t2p_l16_0ee134e0ea_40
                                            value_78 = value_77 == 0.5
                                            value_79 = value_78
                                            if value_78:
                                                value_80 = local_t2p_l20_414de710bd_64
                                                if 2.0 == 0.0:
                                                    value_81 = float('nan')
                                                else:
                                                    try:
                                                        value_81 = math.fmod(value_80, 2.0)
                                                    except ValueError:
                                                        value_81 = float('nan')
                                                value_82 = value_81 != 0.0
                                                value_79 = value_82
                                            value_76 = value_79
                                        value_83 = value_76
                                        if value_76:
                                            value_84 = local_t2p_l16_0ee134e0ea_40
                                            value_85 = local_t2p_l17_abcbcd630c_44
                                            value_86 = value_84 + value_85
                                            value_87 = value_86 > 1.0
                                            value_83 = value_87
                                        if value_83:
                                            def value_88():
                                                nonlocal local_t2p_l13_7c5e0b83ce_25, local_t2p_l14_1e0578a88a_31, local_t2p_l15_c11a0aeb31_36, local_t2p_l16_0ee134e0ea_40, local_t2p_l17_abcbcd630c_44, local_t2p_l20_414de710bd_64
                                                try:
                                                    value_89 = local_t2p_l19_4c1a73dcb3_49.get()
                                                    if value_89 is None:
                                                        raise PortableFault(1, None)
                                                    value_90 = value_89.get()
                                                    value_91 = len(value_90.cells)
                                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                                    value_93 = float(value_92)
                                                    local_t2p_l21_5df930dc86_93 = value_93
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_95 = local_t2p_l21_5df930dc86_93
                                                            value_96 = value_95 > 0.0
                                                            value_97 = value_96
                                                            if value_96:
                                                                value_98 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                if value_98 is None:
                                                                    raise PortableFault(1, None)
                                                                value_99 = value_98.get()
                                                                value_100 = local_t2p_l21_5df930dc86_93
                                                                value_101 = value_100 - 1.0
                                                                value_102 = value_101
                                                                if math.isnan(value_102):
                                                                    value_102 = 0
                                                                elif math.isinf(value_102):
                                                                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                                                else:
                                                                    value_102 = int(value_102)
                                                                value_103 = int(value_102) & ((1 << 64) - 1)
                                                                if value_103 < 0 or value_103 >= len(value_99.cells):
                                                                    raise PortableFault(1, None)
                                                                value_104 = value_99.cells[value_103].get()
                                                                value_105 = value_104 + 1.0
                                                                value_106 = local_t2p_l12_ce5cecb714_1.get()
                                                                value_107 = value_105 >= value_106
                                                                value_97 = value_107
                                                            value_108 = value_97
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_108:
                                                            break
                                                        try:
                                                            try:
                                                                value_109 = local_t2p_l21_5df930dc86_93
                                                                value_110 = value_109 - 1.0
                                                                local_t2p_l21_5df930dc86_93 = value_110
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
                                                with _roots.heap.statement_context:
                                                    value_111 = local_t2p_l21_5df930dc86_93
                                                    value_112 = value_111 == 0.0
                                                    if value_112:
                                                        try:
                                                            value_113 = local_t2p_l15_c11a0aeb31_36
                                                            value_114 = value_113 + 1.0
                                                            local_t2p_l15_c11a0aeb31_36 = value_114
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_115 = _Vector([], 0)
                                                                    local_t2p_l22_ac72df1520_115 = _roots.bind(_Cell(value_115))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_117 = _roots.keep(local_t2p_l22_ac72df1520_115)
                                                                value_118 = value_117
                                                            local_t2p_l19_4c1a73dcb3_49.value = value_118
                                                    else:
                                                        try:
                                                            value_119 = None
                                                            try:
                                                                value_121 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                if value_121 is None:
                                                                    raise PortableFault(1, None)
                                                                value_122 = value_121.get()
                                                                value_120 = value_122
                                                            except PortableFault as value_123:
                                                                value_119 = value_123
                                                                value_120 = None
                                                            value_124 = local_t2p_l21_5df930dc86_93
                                                            value_125 = value_124 - 1.0
                                                            value_126 = value_125
                                                            if math.isnan(value_126):
                                                                value_126 = 0
                                                            elif math.isinf(value_126):
                                                                value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                            else:
                                                                value_126 = int(value_126)
                                                            value_127 = int(value_126) & ((1 << 64) - 1)
                                                            value_128 = local_t2p_l19_4c1a73dcb3_49.get()
                                                            if value_128 is None:
                                                                raise PortableFault(1, None)
                                                            value_129 = value_128.get()
                                                            value_130 = local_t2p_l21_5df930dc86_93
                                                            value_131 = value_130 - 1.0
                                                            value_132 = value_131
                                                            if math.isnan(value_132):
                                                                value_132 = 0
                                                            elif math.isinf(value_132):
                                                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                                            else:
                                                                value_132 = int(value_132)
                                                            value_133 = int(value_132) & ((1 << 64) - 1)
                                                            if value_133 < 0 or value_133 >= len(value_129.cells):
                                                                raise PortableFault(1, None)
                                                            value_134 = value_129.cells[value_133].get()
                                                            value_135 = value_134 + 1.0
                                                            if value_119 is not None:
                                                                raise value_119
                                                            if value_127 < 0 or value_127 >= len(value_120.cells):
                                                                raise PortableFault(1, None)
                                                            value_120.cells[value_127].value = value_135
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_136 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                    if value_136 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_136.get()
                                                                    value_138 = len(value_137.cells)
                                                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                                                    value_140 = float(value_139)
                                                                    value_141 = local_t2p_l21_5df930dc86_93
                                                                    value_142 = value_140 > value_141
                                                                    value_143 = value_142
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_143:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_144 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                        _stmt_stack[-1].append(value_144)
                                                                        if value_144 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_145 = value_144.get()
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = len(value_145.cells)
                                                                        value_147 = int(value_146) & ((1 << 64) - 1)
                                                                        value_148 = value_147 > 0
                                                                        if value_148:
                                                                            with _roots.heap.statement_context:
                                                                                value_149 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                                _stmt_stack[-1].append(value_149)
                                                                                value_150 = local_t2p_l19_4c1a73dcb3_49.get()
                                                                                _stmt_stack[-1].append(value_150)
                                                                                if value_150 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_151 = value_150.get()
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = len(value_151.cells)
                                                                                value_153 = int(value_152) & ((1 << 64) - 1)
                                                                                value_154 = value_153 - 1
                                                                                value_155 = int(value_154) & ((1 << 64) - 1)
                                                                                if value_149 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_156 = value_149.get()
                                                                                _stmt_stack[-1].append(value_156)
                                                                                if value_155 < 0 or value_155 > len(value_156.cells):
                                                                                    raise PortableFault(1, None)
                                                                                for value_157 in value_156.cells[value_155:]:
                                                                                    value_157.clear()
                                                                                del value_156.cells[value_155:]
                                                                        else:
                                                                            pass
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
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_88()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_158 = local_t2p_l16_0ee134e0ea_40
                                        value_159 = local_t2p_l17_abcbcd630c_44
                                        value_160 = value_158 < value_159
                                        if value_160:
                                            def value_161():
                                                nonlocal local_t2p_l13_7c5e0b83ce_25, local_t2p_l14_1e0578a88a_31, local_t2p_l15_c11a0aeb31_36, local_t2p_l16_0ee134e0ea_40, local_t2p_l17_abcbcd630c_44, local_t2p_l20_414de710bd_64
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_161()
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
                                        value_162 = local_t2p_l19_4c1a73dcb3_49.get()
                                        _stmt_stack[-1].append(value_162)
                                        if value_162 is None:
                                            raise PortableFault(1, None)
                                        value_163 = value_162.get()
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = len(value_163.cells)
                                        value_165 = int(value_164) & ((1 << 64) - 1)
                                        value_166 = float(value_165)
                                        value_167 = value_166 > 1100.0
                                        if value_167:
                                            def value_168():
                                                nonlocal local_t2p_l13_7c5e0b83ce_25, local_t2p_l14_1e0578a88a_31, local_t2p_l15_c11a0aeb31_36, local_t2p_l16_0ee134e0ea_40, local_t2p_l17_abcbcd630c_44, local_t2p_l20_414de710bd_64
                                                _stmt_stack.append([])
                                                try:
                                                    raise PortableFault(1, "t2p: binary64 radix fraction exceeded its bound")
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_168()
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
                else:
                    pass
            try:
                local_t2p_l23_70c7383ef8_168 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_170 = local_t2p_l15_c11a0aeb31_36
                        value_171 = local_t2p_l12_ce5cecb714_1.get()
                        if value_171 == 0.0:
                            value_172 = float('nan') if value_170 == 0.0 or math.isnan(value_170) else math.copysign(float('inf'), value_170 * math.copysign(1.0, value_171))
                        else:
                            value_172 = value_170 / value_171
                        value_173 = value_172 >= 9007199254740992.0
                        value_174 = value_173
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_174:
                        break
                    try:
                        try:
                            value_175 = local_t2p_l15_c11a0aeb31_36
                            value_176 = local_t2p_l12_ce5cecb714_1.get()
                            if value_176 == 0.0:
                                value_177 = float('nan') if value_175 == 0.0 or math.isnan(value_175) else math.copysign(float('inf'), value_175 * math.copysign(1.0, value_176))
                            else:
                                value_177 = value_175 / value_176
                            local_t2p_l15_c11a0aeb31_36 = value_177
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_178 = local_t2p_l23_70c7383ef8_168
                            value_179 = "0" + value_178
                            local_t2p_l23_70c7383ef8_168 = value_179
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_180 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_180:
                            break
                        try:
                            try:
                                value_181 = local_t2p_l15_c11a0aeb31_36
                                value_182 = local_t2p_l12_ce5cecb714_1.get()
                                if value_182 == 0.0:
                                    value_183 = float('nan')
                                else:
                                    try:
                                        value_183 = math.fmod(value_181, value_182)
                                    except ValueError:
                                        value_183 = float('nan')
                                local_t2p_l24_80c640f929_183 = value_183
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_185 = local_t2p_l24_80c640f929_183
                                value_186 = local_t2p_l24_80c640f929_183
                                if 1.0 == 0.0:
                                    value_187 = float('nan')
                                else:
                                    try:
                                        value_187 = math.fmod(value_186, 1.0)
                                    except ValueError:
                                        value_187 = float('nan')
                                value_188 = value_185 - value_187
                                local_t2p_l25_e68f9c066f_188 = value_188
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_190 = state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b.get()
                                value_191 = local_t2p_l25_e68f9c066f_188
                                value_192 = value_191
                                if math.isnan(value_192):
                                    value_192 = 0
                                elif math.isinf(value_192):
                                    value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                else:
                                    value_192 = int(value_192)
                                value_193 = int(value_192) & ((1 << 64) - 1)
                                if value_193 < 0 or value_193 >= len(value_190):
                                    raise PortableFault(1, None)
                                value_194 = value_190[value_193]
                                value_195 = local_t2p_l23_70c7383ef8_168
                                value_196 = value_194 + value_195
                                local_t2p_l23_70c7383ef8_168 = value_196
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_197 = local_t2p_l15_c11a0aeb31_36
                                value_198 = local_t2p_l24_80c640f929_183
                                value_199 = value_197 - value_198
                                value_200 = local_t2p_l12_ce5cecb714_1.get()
                                if value_200 == 0.0:
                                    value_201 = float('nan') if value_199 == 0.0 or math.isnan(value_199) else math.copysign(float('inf'), value_199 * math.copysign(1.0, value_200))
                                else:
                                    value_201 = value_199 / value_200
                                local_t2p_l15_c11a0aeb31_36 = value_201
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_202 = local_t2p_l15_c11a0aeb31_36
                                value_203 = value_202 <= 0.0
                                if value_203:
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
                value_204 = local_t2p_l19_4c1a73dcb3_49.get()
                _stmt_stack[-1].append(value_204)
                if value_204 is None:
                    raise PortableFault(1, None)
                value_205 = value_204.get()
                _stmt_stack[-1].append(value_205)
                value_206 = len(value_205.cells)
                value_207 = int(value_206) & ((1 << 64) - 1)
                value_208 = float(value_207)
                value_209 = value_208 != 0.0
                if value_209:
                    try:
                        value_210 = local_t2p_l23_70c7383ef8_168
                        value_211 = value_210 + "."
                        local_t2p_l23_70c7383ef8_168 = value_211
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l26_3953cfda15_211 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_213 = local_t2p_l26_3953cfda15_211
                                    value_214 = local_t2p_l19_4c1a73dcb3_49.get()
                                    if value_214 is None:
                                        raise PortableFault(1, None)
                                    value_215 = value_214.get()
                                    value_216 = len(value_215.cells)
                                    value_217 = int(value_216) & ((1 << 64) - 1)
                                    value_218 = float(value_217)
                                    value_219 = value_213 < value_218
                                    value_220 = value_219
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_220:
                                    break
                                try:
                                    try:
                                        value_221 = local_t2p_l23_70c7383ef8_168
                                        value_222 = state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b.get()
                                        value_223 = local_t2p_l19_4c1a73dcb3_49.get()
                                        if value_223 is None:
                                            raise PortableFault(1, None)
                                        value_224 = value_223.get()
                                        value_225 = local_t2p_l26_3953cfda15_211
                                        value_226 = value_225
                                        if math.isnan(value_226):
                                            value_226 = 0
                                        elif math.isinf(value_226):
                                            value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                                        else:
                                            value_226 = int(value_226)
                                        value_227 = int(value_226) & ((1 << 64) - 1)
                                        if value_227 < 0 or value_227 >= len(value_224.cells):
                                            raise PortableFault(1, None)
                                        value_228 = value_224.cells[value_227].get()
                                        value_229 = value_228
                                        if math.isnan(value_229):
                                            value_229 = 0
                                        elif math.isinf(value_229):
                                            value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                        else:
                                            value_229 = int(value_229)
                                        value_230 = int(value_229) & ((1 << 64) - 1)
                                        if value_230 < 0 or value_230 >= len(value_222):
                                            raise PortableFault(1, None)
                                        value_231 = value_222[value_230]
                                        value_232 = value_221 + value_231
                                        local_t2p_l23_70c7383ef8_168 = value_232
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
                                        value_233 = local_t2p_l26_3953cfda15_211
                                        value_234 = value_233 + 1.0
                                        local_t2p_l26_3953cfda15_211 = value_234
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
                value_235 = local_t2p_l13_7c5e0b83ce_25
                if value_235:
                    value_237 = local_t2p_l23_70c7383ef8_168
                    value_238 = "-" + value_237
                    value_236 = value_238
                else:
                    value_239 = local_t2p_l23_70c7383ef8_168
                    value_236 = value_239
                return value_236
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_number_radix_ts_t2p_inert_static__48db9cdbae(state) -> None:
    "Generated function: fn_t2p_rt_number_radix_ts_t2p_inert_static__48db9cdbae"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1(state) -> str:
    "Generated function: fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "0123456789abcdefghijklmnopqrstuvwxyz"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911(state) -> float:
    "Generated function: fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 5e-324
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_7ae0659c9e(state) -> str:
    "Generated function: fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_7ae0659c9e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1(state)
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

def fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_843fd8e97f(state) -> float:
    "Generated function: fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_843fd8e97f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911(state)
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
