# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_RecordFields):
    "Source record: t2p_u7432705f72745f696e746c5f7365676d656e7465725f7473_s5365676d656e7465645f31353236"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(0)

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(1)

class Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_RecordFields):
    "Source record: t2p_u7432705f72745f696e746c5f7365676d656e7465725f7473_s497465726174696f6e5f31353735"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(1)

_linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = False
def fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, local_t2p_l3_4724bf89c3_0) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875"
    global _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875, unit_2c61c2303840
    if not _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875:
        from pcc_js.runtime.units.runtime_source import grapheme_break_table_7b1895b82f as unit_2c61c2303840
        _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l4_683efe3e44_1 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                local_t2p_l5_b0cb50bf84_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_9 = local_t2p_l5_b0cb50bf84_7
                        value_10 = local_t2p_l4_683efe3e44_1
                        value_11 = value_9 - value_10
                        value_12 = value_11 > 1.0
                        value_13 = value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_13:
                        break
                    try:
                        try:
                            value_14 = local_t2p_l4_683efe3e44_1
                            value_15 = local_t2p_l5_b0cb50bf84_7
                            value_16 = local_t2p_l4_683efe3e44_1
                            value_17 = value_15 - value_16
                            value_18 = local_t2p_l5_b0cb50bf84_7
                            value_19 = local_t2p_l4_683efe3e44_1
                            value_20 = value_18 - value_19
                            if 2.0 == 0.0:
                                value_21 = float('nan')
                            else:
                                try:
                                    value_21 = math.fmod(value_20, 2.0)
                                except ValueError:
                                    value_21 = float('nan')
                            value_22 = value_17 - value_21
                            if 2.0 == 0.0:
                                value_23 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, 2.0))
                            else:
                                value_23 = value_22 / 2.0
                            value_24 = value_14 + value_23
                            local_t2p_l6_67104717c4_24 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l6_67104717c4_24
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
                            value_32 = local_t2p_l3_4724bf89c3_0.get()
                            value_33 = value_32 * 32.0
                            value_34 = value_33 + 31.0
                            value_35 = value_31 > value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l6_67104717c4_24
                                    local_t2p_l5_b0cb50bf84_7 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_37 = local_t2p_l6_67104717c4_24
                                    local_t2p_l4_683efe3e44_1 = value_37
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
            try:
                value_38 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = local_t2p_l4_683efe3e44_1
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
                if 32.0 == 0.0:
                    value_44 = float('nan')
                else:
                    try:
                        value_44 = math.fmod(value_43, 32.0)
                    except ValueError:
                        value_44 = float('nan')
                local_t2p_l7_cf2c831fd4_44 = value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l7_cf2c831fd4_44
                value_47 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                value_48 = value_46 == value_47
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l3_4724bf89c3_0.get()
                    value_51 = value_50 - 44032.0
                    if 28.0 == 0.0:
                        value_52 = float('nan')
                    else:
                        try:
                            value_52 = math.fmod(value_51, 28.0)
                        except ValueError:
                            value_52 = float('nan')
                    value_53 = value_52 != 0.0
                    value_49 = value_53
                if value_49:
                    value_55 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                    value_54 = value_55
                else:
                    value_56 = local_t2p_l7_cf2c831fd4_44
                    value_54 = value_56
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

def fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472"
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l8_73d7c64049_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = local_t2p_l9_48b1474cb7_1.get()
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
                local_t2p_l10_bfb1783f2d_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10_bfb1783f2d_8
                value_11 = value_10 >= 55296.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l10_bfb1783f2d_8
                    value_14 = value_13 <= 56319.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l9_48b1474cb7_1.get()
                    value_17 = value_16 + 1.0
                    value_18 = local_t2p_l8_73d7c64049_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = len(value_19.cells)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_17 < value_22
                    value_15 = value_23
                if value_15:
                    try:
                        value_24 = local_t2p_l8_73d7c64049_0.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = local_t2p_l9_48b1474cb7_1.get()
                        value_27 = value_26 + 1.0
                        value_28 = value_27
                        if math.isnan(value_28):
                            value_28 = 0
                        elif math.isinf(value_28):
                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                        else:
                            value_28 = int(value_28)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        if value_29 < 0 or value_29 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_30 = value_25.cells[value_29].get()
                        local_t2p_l11_3de17e38ad_30 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l11_3de17e38ad_30
                        value_33 = value_32 >= 56320.0
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l11_3de17e38ad_30
                            value_36 = value_35 <= 57343.0
                            value_34 = value_36
                        if value_34:
                            try:
                                value_37 = local_t2p_l10_bfb1783f2d_8
                                value_38 = value_37 - 55296.0
                                value_39 = value_38 * 1024.0
                                value_40 = local_t2p_l11_3de17e38ad_30
                                value_41 = value_40 - 56320.0
                                value_42 = value_39 + value_41
                                value_43 = value_42 + 65536.0
                                return value_43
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
                value_44 = local_t2p_l10_bfb1783f2d_8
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

def fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f"
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l13_7c5e0b83ce_1.get()
                local_t2p_l14_1e0578a88a_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = -(1.0)
                local_t2p_l15_c11a0aeb31_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l16_0ee134e0ea_6 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l17_abcbcd630c_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l18_8601e4b9fd_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_10 = local_t2p_l14_1e0578a88a_3
                        value_11 = local_t2p_l12_ce5cecb714_0.get()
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
                            value_18 = local_t2p_l12_ce5cecb714_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l14_1e0578a88a_3
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, value_19, value_21)
                            local_t2p_l19_4c1a73dcb3_22 = value_22
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l19_4c1a73dcb3_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, value_25)
                            local_t2p_l20_414de710bd_26 = value_26
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l20_414de710bd_26
                            value_29 = state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33.get()
                            value_30 = value_28 == value_29
                            value_31 = value_30
                            if not value_30:
                                value_32 = local_t2p_l20_414de710bd_26
                                value_33 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.get()
                                value_34 = value_32 == value_33
                                value_31 = value_34
                            value_35 = value_31
                            if not value_31:
                                value_36 = local_t2p_l20_414de710bd_26
                                value_37 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.get()
                                value_38 = value_36 == value_37
                                value_35 = value_38
                            value_39 = value_35
                            if not value_35:
                                value_40 = local_t2p_l20_414de710bd_26
                                value_41 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                value_42 = value_40 == value_41
                                value_39 = value_42
                            local_t2p_l21_5df930dc86_42 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l15_c11a0aeb31_5
                            value_45 = value_44 >= 0.0
                            if value_45:
                                try:
                                    local_t2p_l22_ac72df1520_45 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l15_c11a0aeb31_5
                                    value_48 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.get()
                                    value_49 = value_47 == value_48
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42, local_t2p_l22_ac72df1520_45
                                            try:
                                                value_51 = local_t2p_l20_414de710bd_26
                                                value_52 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                value_53 = value_51 == value_52
                                                local_t2p_l22_ac72df1520_45 = value_53
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
                                    else:
                                        def value_54():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42, local_t2p_l22_ac72df1520_45
                                            with _roots.heap.statement_context:
                                                value_55 = local_t2p_l15_c11a0aeb31_5
                                                value_56 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                value_57 = value_55 == value_56
                                                value_58 = value_57
                                                if not value_57:
                                                    value_59 = local_t2p_l15_c11a0aeb31_5
                                                    value_60 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.get()
                                                    value_61 = value_59 == value_60
                                                    value_58 = value_61
                                                value_62 = value_58
                                                if not value_58:
                                                    value_63 = local_t2p_l20_414de710bd_26
                                                    value_64 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.get()
                                                    value_65 = value_63 == value_64
                                                    value_62 = value_65
                                                value_66 = value_62
                                                if not value_62:
                                                    value_67 = local_t2p_l20_414de710bd_26
                                                    value_68 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                    value_69 = value_67 == value_68
                                                    value_66 = value_69
                                                value_70 = value_66
                                                if not value_66:
                                                    value_71 = local_t2p_l20_414de710bd_26
                                                    value_72 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.get()
                                                    value_73 = value_71 == value_72
                                                    value_70 = value_73
                                                if value_70:
                                                    try:
                                                        local_t2p_l22_ac72df1520_45 = False
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l21_5df930dc86_42
                                                        value_75 = value_74
                                                        if not value_74:
                                                            value_76 = local_t2p_l20_414de710bd_26
                                                            value_77 = state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d.get()
                                                            value_78 = value_76 == value_77
                                                            value_75 = value_78
                                                        value_79 = value_75
                                                        if not value_75:
                                                            value_80 = local_t2p_l15_c11a0aeb31_5
                                                            value_81 = state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486.get()
                                                            value_82 = value_80 == value_81
                                                            value_79 = value_82
                                                        if value_79:
                                                            try:
                                                                local_t2p_l22_ac72df1520_45 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_83 = local_t2p_l15_c11a0aeb31_5
                                                                value_84 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.get()
                                                                value_85 = value_83 == value_84
                                                                if value_85:
                                                                    try:
                                                                        value_86 = local_t2p_l20_414de710bd_26
                                                                        value_87 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.get()
                                                                        value_88 = value_86 == value_87
                                                                        value_89 = value_88
                                                                        if not value_88:
                                                                            value_90 = local_t2p_l20_414de710bd_26
                                                                            value_91 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                            value_92 = value_90 == value_91
                                                                            value_89 = value_92
                                                                        value_93 = value_89
                                                                        if not value_89:
                                                                            value_94 = local_t2p_l20_414de710bd_26
                                                                            value_95 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                                                                            value_96 = value_94 == value_95
                                                                            value_93 = value_96
                                                                        value_97 = value_93
                                                                        if not value_93:
                                                                            value_98 = local_t2p_l20_414de710bd_26
                                                                            value_99 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                                                                            value_100 = value_98 == value_99
                                                                            value_97 = value_100
                                                                        local_t2p_l22_ac72df1520_45 = value_97
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_101 = local_t2p_l15_c11a0aeb31_5
                                                                        value_102 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                                                                        value_103 = value_101 == value_102
                                                                        value_104 = value_103
                                                                        if not value_103:
                                                                            value_105 = local_t2p_l15_c11a0aeb31_5
                                                                            value_106 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                            value_107 = value_105 == value_106
                                                                            value_104 = value_107
                                                                        if value_104:
                                                                            try:
                                                                                value_108 = local_t2p_l20_414de710bd_26
                                                                                value_109 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                                value_110 = value_108 == value_109
                                                                                value_111 = value_110
                                                                                if not value_110:
                                                                                    value_112 = local_t2p_l20_414de710bd_26
                                                                                    value_113 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                    value_114 = value_112 == value_113
                                                                                    value_111 = value_114
                                                                                local_t2p_l22_ac72df1520_45 = value_111
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_115 = local_t2p_l15_c11a0aeb31_5
                                                                                value_116 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                                                                                value_117 = value_115 == value_116
                                                                                value_118 = value_117
                                                                                if not value_117:
                                                                                    value_119 = local_t2p_l15_c11a0aeb31_5
                                                                                    value_120 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                    value_121 = value_119 == value_120
                                                                                    value_118 = value_121
                                                                                if value_118:
                                                                                    def value_122():
                                                                                        nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42, local_t2p_l22_ac72df1520_45
                                                                                        try:
                                                                                            value_123 = local_t2p_l20_414de710bd_26
                                                                                            value_124 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                            value_125 = value_123 == value_124
                                                                                            local_t2p_l22_ac72df1520_45 = value_125
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    value_122()
                                                                                else:
                                                                                    def value_126():
                                                                                        nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42, local_t2p_l22_ac72df1520_45
                                                                                        with _roots.heap.statement_context:
                                                                                            value_127 = local_t2p_l20_414de710bd_26
                                                                                            value_128 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.get()
                                                                                            value_129 = value_127 == value_128
                                                                                            if value_129:
                                                                                                try:
                                                                                                    value_130 = local_t2p_l17_abcbcd630c_7
                                                                                                    value_131 = value_130 == 2.0
                                                                                                    local_t2p_l22_ac72df1520_45 = value_131
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            else:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_132 = local_t2p_l20_414de710bd_26
                                                                                                    value_133 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.get()
                                                                                                    value_134 = value_132 == value_133
                                                                                                    if value_134:
                                                                                                        try:
                                                                                                            value_135 = local_t2p_l18_8601e4b9fd_8
                                                                                                            value_136 = value_135 == 2.0
                                                                                                            local_t2p_l22_ac72df1520_45 = value_136
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_137 = local_t2p_l20_414de710bd_26
                                                                                                            value_138 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                                                                                            value_139 = value_137 == value_138
                                                                                                            if value_139:
                                                                                                                try:
                                                                                                                    value_140 = local_t2p_l15_c11a0aeb31_5
                                                                                                                    value_141 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                                                                                                    value_142 = value_140 == value_141
                                                                                                                    value_143 = value_142
                                                                                                                    if value_142:
                                                                                                                        value_144 = local_t2p_l16_0ee134e0ea_6
                                                                                                                        value_143 = value_144
                                                                                                                    local_t2p_l22_ac72df1520_45 = value_143
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                            else:
                                                                                                                pass
                                                                                    value_126()
                                        value_54()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l22_ac72df1520_45
                                    value_146 = not (value_145)
                                    if value_146:
                                        def value_147():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42, local_t2p_l22_ac72df1520_45
                                            _stmt_stack.append([])
                                            try:
                                                value_148 = local_t2p_l14_1e0578a88a_3
                                                return (value_148,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_147()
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
                            else:
                                pass
                        try:
                            value_149 = local_t2p_l20_414de710bd_26
                            value_150 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                            value_151 = value_149 == value_150
                            value_152 = value_151
                            if value_151:
                                value_153 = local_t2p_l15_c11a0aeb31_5
                                value_154 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                value_155 = value_153 == value_154
                                value_156 = value_155
                                if value_155:
                                    value_157 = local_t2p_l16_0ee134e0ea_6
                                    value_156 = value_157
                                value_158 = not (value_156)
                                value_152 = value_158
                            local_t2p_l16_0ee134e0ea_6 = value_152
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l20_414de710bd_26
                            value_160 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.get()
                            value_161 = value_159 == value_160
                            if value_161:
                                try:
                                    local_t2p_l17_abcbcd630c_7 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l17_abcbcd630c_7
                                    value_163 = value_162 == 1.0
                                    value_164 = value_163
                                    if value_163:
                                        value_165 = local_t2p_l21_5df930dc86_42
                                        value_164 = value_165
                                    if value_164:
                                        def value_166():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42
                                            _stmt_stack.append([])
                                            try:
                                                value_167 = local_t2p_l20_414de710bd_26
                                                value_168 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                                value_169 = value_167 == value_168
                                                if value_169:
                                                    value_170 = 2.0
                                                else:
                                                    value_170 = 1.0
                                                local_t2p_l17_abcbcd630c_7 = value_170
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_166()
                                    else:
                                        def value_171():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42
                                            try:
                                                local_t2p_l17_abcbcd630c_7 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.statement_context:
                            value_172 = local_t2p_l20_414de710bd_26
                            value_173 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.get()
                            value_174 = value_172 == value_173
                            if value_174:
                                try:
                                    local_t2p_l18_8601e4b9fd_8 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_175 = local_t2p_l18_8601e4b9fd_8
                                    value_176 = value_175 > 0.0
                                    value_177 = value_176
                                    if value_176:
                                        value_178 = local_t2p_l20_414de710bd_26
                                        value_179 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.get()
                                        value_180 = value_178 == value_179
                                        value_177 = value_180
                                    if value_177:
                                        def value_181():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42
                                            try:
                                                local_t2p_l18_8601e4b9fd_8 = 2.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_181()
                                    else:
                                        def value_182():
                                            nonlocal local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_22, local_t2p_l20_414de710bd_26, local_t2p_l21_5df930dc86_42
                                            with _roots.heap.statement_context:
                                                value_183 = local_t2p_l18_8601e4b9fd_8
                                                value_184 = value_183 > 0.0
                                                value_185 = value_184
                                                if value_184:
                                                    value_186 = local_t2p_l20_414de710bd_26
                                                    value_187 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.get()
                                                    value_188 = value_186 == value_187
                                                    value_189 = value_188
                                                    if not value_188:
                                                        value_190 = local_t2p_l20_414de710bd_26
                                                        value_191 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                                        value_192 = value_190 == value_191
                                                        value_189 = value_192
                                                    value_185 = value_189
                                                value_193 = not (value_185)
                                                if value_193:
                                                    try:
                                                        local_t2p_l18_8601e4b9fd_8 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_182()
                        try:
                            value_194 = local_t2p_l20_414de710bd_26
                            local_t2p_l15_c11a0aeb31_5 = value_194
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l14_1e0578a88a_3
                            value_196 = local_t2p_l19_4c1a73dcb3_22
                            value_197 = value_196 > 65535.0
                            if value_197:
                                value_198 = 2.0
                            else:
                                value_198 = 1.0
                            value_199 = value_195 + value_198
                            local_t2p_l14_1e0578a88a_3 = value_199
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_200 = local_t2p_l14_1e0578a88a_3
                return value_200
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8 = False
def fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l26_3953cfda15_4 = value_4
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l26_3953cfda15_4
                value_7 = value_6.tag
                value_8 = value_7 == 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l26_3953cfda15_4
                        if value_9.tag != 7:
                            raise PortableFault(1, None)
                        value_10 = value_9._read(0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("segment")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l23_70c7383ef8_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24_80c640f929_1.get()
                        value_18 = value_17
                        if math.isnan(value_18):
                            value_18 = 0
                        elif math.isinf(value_18):
                            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                        else:
                            value_18 = int(value_18)
                        value_19 = int(value_18) & ((1 << 64) - 1)
                        value_20 = local_t2p_l25_e68f9c066f_2.get()
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        if value_19 < 0 or value_22 < value_19 or value_22 > len(value_16.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_23 = _roots.keep(bytearray())
                        for value_24 in range(value_19, value_22):
                            value_25 = _roots.keep(value_16.cells[value_24].get())
                            if not (0 <= value_25 <= 65535) or int(value_25) != value_25:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_26 = int(value_25)
                            value_23.append(value_26 & 255)
                            value_23.append(value_26 >> 8)
                        try:
                            value_27 = value_23.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        state._heap.poll()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(True)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_11, value_12, value_30, value_31, value_32, value_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l26_3953cfda15_4
                        if value_35.tag != 7:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("index")
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l24_80c640f929_1.get()
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        state._heap.poll()
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_37, value_38, value_42, value_43, value_44, value_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l26_3953cfda15_4
                        if value_47.tag != 7:
                            raise PortableFault(1, None)
                        value_48 = value_47._read(0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("input")
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l23_70c7383ef8_0.get()
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        state._heap.poll()
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(True)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_49, value_50, value_56, value_57, value_58, value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l26_3953cfda15_4
                _roots.operands[0].append(value_61)
                return value_61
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

_linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233 = False
def fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233"
    global _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l29_4c5d1997b2_3 = value_3
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29_4c5d1997b2_3
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l29_4c5d1997b2_3
                        if value_8.tag != 7:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("value")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l27_bbe1d21ecf_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_10, value_11, value_13, value_14, value_15, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l29_4c5d1997b2_3
                        if value_18.tag != 7:
                            raise PortableFault(1, None)
                        value_19 = value_18._read(0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("done")
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l28_fa5f01525c_1.get()
                        value_23 = value_22
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_20, value_21, value_25, value_26, value_27, value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l29_4c5d1997b2_3
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = False
def fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c, unit_232313f05355, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30_f4b3324412_0.get()
                value_4 = "Method " + value_3
                value_5 = value_4 + " called on incompatible receiver "
                value_6 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_292_f2c1dde707(state, value_7)
                value_9 = value_5 + value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = False
def fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l32_adacdc6612_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("%Segments.prototype%.containing")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l32_adacdc6612_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, value_12, value_14)
                        _stmt_stack[-1].append(value_15)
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
                value_16 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                _stmt_stack[-1].append(value_18)
                value_19 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                _stmt_stack[-1].append(value_19)
                if not isinstance(value_16, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_16.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
                value_20 = _roots.keep(value_16.entries.get(id(value_18)))
                if value_20 is None:
                    value_21 = value_19
                else:
                    value_21 = value_20[1]
                value_22 = _roots.keep(value_21)
                local_t2p_l34_ff37ecc8ca_22 = value_22
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(0.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_28)
                local_t2p_l35_b2aa569bbd_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l35_b2aa569bbd_29
                value_32 = value_31 < 0.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l35_b2aa569bbd_29
                    value_35 = local_t2p_l34_ff37ecc8ca_22
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_34 >= value_41
                    value_33 = value_42
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_43)
                        state._heap.poll()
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
            try:
                local_t2p_l36_817f2a98e4_43 = 0.0
            finally:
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
                            value_45 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l34_ff37ecc8ca_22
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l36_817f2a98e4_43
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_49, value_51)
                                local_t2p_l37_91a9f6584d_52 = value_52
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l35_b2aa569bbd_29
                                value_55 = local_t2p_l37_91a9f6584d_52
                                value_56 = value_54 < value_55
                                if value_56:
                                    with _roots.heap.statement_context:
                                        value_57 = local_t2p_l34_ff37ecc8ca_22
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l36_817f2a98e4_43
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l37_91a9f6584d_52
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_58, value_60, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        _roots.operands[0].append(value_63)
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
                            try:
                                value_64 = local_t2p_l37_91a9f6584d_52
                                local_t2p_l36_817f2a98e4_43 = value_64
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = False
def fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l38_1ba6fabe56_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("%SegmentIsPrototype%[@@iterator]")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l38_1ba6fabe56_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, value_12, value_14)
                        _stmt_stack[-1].append(value_15)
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
                value_16 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l40_8779ef86a9_22 = value_22
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l38_1ba6fabe56_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25.tag != 7:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                        _stmt_stack[-1].append(value_27)
                        if not isinstance(value_24, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
                        value_28 = _roots.keep(value_24.entries.get(id(value_26)))
                        if value_28 is None:
                            value_29 = value_27
                        else:
                            value_29 = value_28[1]
                        value_30 = _roots.keep(value_29)
                        value_31 = _roots.keep(Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_30, 0.0))
                        local_t2p_l41_2e65edf862_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l41_2e65edf862_31)
                    value_34 = value_33
                local_t2p_l42_cf6373f4d7_34 = value_34
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l40_8779ef86a9_22
                value_38 = local_t2p_l42_cf6373f4d7_34
                if not isinstance(value_36, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_36.check(state._heap, value_37, 1, "t2p: invalid weak-table handle")
                value_36.set_entry(value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l40_8779ef86a9_22
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_40,))
                _roots.operands[0].append(value_41)
                return value_41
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = False
def fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l43_afdf41e8b9_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("%SegmentIterator.prototype%.next")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l43_afdf41e8b9_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, value_12, value_14)
                        _stmt_stack[-1].append(value_15)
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
                value_16 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                _stmt_stack[-1].append(value_18)
                value_19 = state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158.get()
                _stmt_stack[-1].append(value_19)
                if not isinstance(value_16, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_16.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
                value_20 = _roots.keep(value_16.entries.get(id(value_18)))
                if value_20 is None:
                    value_21 = value_19
                else:
                    value_21 = value_20[1]
                value_22 = _roots.keep(value_21)
                local_t2p_l45_43479e4ff3_22 = value_22
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l45_43479e4ff3_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = local_t2p_l45_43479e4ff3_22
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_26 >= value_35
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_37)
                        state._heap.poll()
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l45_43479e4ff3_22
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                local_t2p_l46_1d7e83e9bb_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l45_43479e4ff3_22
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                value_50 = local_t2p_l45_43479e4ff3_22
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l46_1d7e83e9bb_43
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_55, value_57)
                if value_45 is not None:
                    raise value_45
                value_46._cell(1).value = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l45_43479e4ff3_22
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l46_1d7e83e9bb_43
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l45_43479e4ff3_22
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_62, value_64, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(False)
                _stmt_stack[-1].append(value_71)
                value_72 = fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_70, value_71)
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

_linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = False
def fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3) -> str:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422"
    global _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l48_6e13c3f6c3_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l51_495981ac44_9 = value_9
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l51_495981ac44_9
                value_12 = value_11.tag
                value_13 = value_12 == 0
                if value_13:
                    try:
                        value_14 = local_t2p_l50_a93244f920_3.get()
                        return value_14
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
                value_15 = local_t2p_l51_495981ac44_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_16)
                local_t2p_l52_4223434bf1_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l53_5fc9cb59f5_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l53_5fc9cb59f5_18
                            value_21 = local_t2p_l49_dfa465f779_2.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l49_dfa465f779_2.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l53_5fc9cb59f5_18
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
                                value_34 = local_t2p_l52_4223434bf1_17
                                value_35 = value_33 == value_34
                                if value_35:
                                    try:
                                        value_36 = local_t2p_l52_4223434bf1_17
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l53_5fc9cb59f5_18
                                value_38 = value_37 + 1.0
                                local_t2p_l53_5fc9cb59f5_18 = value_38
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
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l52_4223434bf1_17
                value_42 = "Value " + value_41
                value_43 = value_42 + " out of range for Intl.Segmenter options property "
                value_44 = local_t2p_l48_6e13c3f6c3_1.get()
                value_45 = value_43 + value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_40, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_48)
                _stmt_stack[-1].append(value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l50_a93244f920_3.get()
                return value_50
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, unit_232313f05355
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Intl.Segmenter requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = False
def fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l58_6c79e4146d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l59_1390630493_11 = value_11
                _roots.scopes[-1].append(local_t2p_l59_1390630493_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l58_6c79e4146d_6
                value_14 = value_13.tag
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: Intl.Segmenter locales need their original canonicalization")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_16)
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
                local_t2p_l60_9f8a8b22eb_17 = "grapheme"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l59_1390630493_11
                value_20 = value_19.tag
                value_21 = value_20 != 0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l59_1390630493_11
                        value_23 = value_22.tag
                        value_24 = value_23 != 7
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                value_25 = _Cell("invalid_argument")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_25)
                                _stmt_stack[-1].append(value_26)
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
                        value_27 = local_t2p_l59_1390630493_11
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("localeMatcher")
                        _stmt_stack[-1].append(value_29)
                        with _roots.heap.scope_context:
                            try:
                                value_30 = _Cell("lookup")
                                value_31 = _Cell("best fit")
                                value_32 = _Vector([value_30, value_31], 2)
                                local_t2p_l61_2f58a2b6a6_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l61_2f58a2b6a6_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("best fit")
                        _stmt_stack[-1].append(value_37)
                        value_38 = fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_28, value_29, value_36, value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l59_1390630493_11
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("granularity")
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = _Cell("grapheme")
                                value_43 = _Cell("word")
                                value_44 = _Cell("sentence")
                                value_45 = _Vector([value_42, value_43, value_44], 3)
                                local_t2p_l62_b3013a9588_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l62_b3013a9588_45)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("grapheme")
                        _stmt_stack[-1].append(value_50)
                        value_51 = fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_40, value_41, value_49, value_50)
                        local_t2p_l60_9f8a8b22eb_17 = value_51
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l60_9f8a8b22eb_17
                value_53 = value_52 != "grapheme"
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l60_9f8a8b22eb_17
                        value_55 = "t2p: Intl.Segmenter granularity " + value_54
                        value_56 = value_55 + " needs its original break rules"
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_57)
                        _stmt_stack[-1].append(value_58)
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
                value_59 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = value_59.tag
                value_61 = value_60 == 7
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l56_3eec12e389_0.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63.tag != 7:
                            raise PortableFault(1, None)
                        value_64 = value_63._read(0)
                        _stmt_stack[-1].append(value_64)
                        if not isinstance(value_62, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_62.check(state._heap, value_64, 1, "t2p: invalid weak-table handle")
                        value_62.set_entry(value_64, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l56_3eec12e389_0.get()
                _roots.operands[0].append(value_65)
                return value_65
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l63_db453540ac_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Intl.Segmenter")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("segment")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l63_db453540ac_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_12, value_13, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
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
                value_17 = local_t2p_l64_adcd6ff785_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_21)
                local_t2p_l65_f9c133897b_22 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_24)
                value_25 = value_24
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l66_5e235f308e_30 = value_30
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_32 = local_t2p_l65_f9c133897b_22
                        with _roots.heap.scope_context:
                            try:
                                value_33 = local_t2p_l65_f9c133897b_22
                                value_34 = value_33.encode('utf-16-le')
                                def value_35(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_36 = value_35(value_34)
                                local_t2p_l67_c324e1f797_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l67_c324e1f797_36)
                            value_39 = value_38
                        value_40 = _roots.keep(Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(value_32, value_39))
                        local_t2p_l68_7c1e8a52bd_40 = _roots.bind(_Cell(value_40))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l68_7c1e8a52bd_40)
                    value_43 = value_42
                local_t2p_l69_b7c6e616fa_43 = value_43
                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l66_5e235f308e_30
                value_47 = local_t2p_l69_b7c6e616fa_43
                if not isinstance(value_45, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_45.check(state._heap, value_46, 1, "t2p: invalid weak-table handle")
                value_45.set_entry(value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l66_5e235f308e_30
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_49,))
                _roots.operands[0].append(value_50)
                return value_50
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

_linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = False
def fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2) -> None:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb"
    global _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                local_t2p_l73_0c46b7f83c_4 = value_4
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l71_410ee583b3_1.get()
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = local_t2p_l73_0c46b7f83c_4
                        value_14 = local_t2p_l73_0c46b7f83c_4
                        value_15 = local_t2p_l73_0c46b7f83c_4
                        value_16 = local_t2p_l72_8a8b358134_2.get()
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_12, value_13, value_14, value_15, False, False, True, True, value_16))
                        local_t2p_l74_dfd2936577_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l74_dfd2936577_17)
                    value_20 = value_19
                value_21 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_20))
                    value_22 = len(value_9.cells)
                    value_9.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                    if value_9.capacity != value_21:
                        value_9.owner = object()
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

_linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = False
def fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28"
    global _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28, unit_0a6bd290a948, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("containing")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("containing")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_6, value_7, value_14, value_15, value_16, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("iterator")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_26()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_24, value_25, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_20, value_23, value_30, value_31, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("next")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("next")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                def value_40():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_40()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_38, value_39, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_36, value_37, value_44, value_45, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = "Segmenter String Iterator"
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                _stmt_stack[-1].append(value_55)
                state._heap.poll()
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_50, value_53, value_56, value_57, value_58, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = _Cell("Segmenter")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(0.0)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_63()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_66()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_61, value_62, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l75_8904cfc5f1_69 = value_69
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_71)
                value_72 = value_71
                _stmt_stack[-1].append(value_72)
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_74, value_76)
                _stmt_stack[-1].append(value_77)
                local_t2p_l76_7abea40ec6_77 = value_77
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l76_7abea40ec6_77
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("constructor")
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l75_8904cfc5f1_69
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_80, value_81, value_83, value_84, value_85, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l76_7abea40ec6_77
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("Intl.Segmenter.prototype.resolvedOptions")
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_89, value_90, value_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l76_7abea40ec6_77
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("segment")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("segment")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(1.0)
                _stmt_stack[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_98()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_96, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(False)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_94, value_95, value_102, value_103, value_104, value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l76_7abea40ec6_77
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_109)
                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = "Intl.Segmenter"
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                _stmt_stack[-1].append(value_113)
                state._heap.poll()
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(True)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_108, value_111, value_114, value_115, value_116, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l75_8904cfc5f1_69
                value_120 = value_119.tag
                value_121 = value_120 == 7
                if value_121:
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l75_8904cfc5f1_69
                        if value_122.tag != 7:
                            raise PortableFault(1, None)
                        value_123 = value_122._read(0)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("prototype")
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l76_7abea40ec6_77
                        value_127 = value_126
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_127,))
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(False)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(False)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(False)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_124, value_125, value_129, value_130, value_131, value_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l75_8904cfc5f1_69
                        if value_134.tag != 7:
                            raise PortableFault(1, None)
                        value_135 = value_134._read(0)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("Intl.Segmenter.supportedLocalesOf")
                        _stmt_stack[-1].append(value_138)
                        value_139 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_136, value_137, value_138)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_140)
                local_t2p_l77_93acd82ba8_140 = _roots.bind(_Cell(value_140))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l77_93acd82ba8_140.get()
                _stmt_stack[-1].append(value_142)
                value_143 = value_142.tag
                value_144 = value_143 == 7
                if value_144:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_145 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_145)
                            if value_145.tag != 7:
                                raise PortableFault(1, None)
                            value_146 = value_145._read(0)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell("getCanonicalLocales")
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell("Intl.getCanonicalLocales")
                            _stmt_stack[-1].append(value_149)
                            value_150 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_147, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_151 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_151)
                            if value_151.tag != 7:
                                raise PortableFault(1, None)
                            value_152 = value_151._read(0)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell("supportedValuesOf")
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell("Intl.supportedValuesOf")
                            _stmt_stack[-1].append(value_155)
                            value_156 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_153, value_154, value_155)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_157 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_157)
                            if value_157.tag != 7:
                                raise PortableFault(1, None)
                            value_158 = value_157._read(0)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell("DateTimeFormat")
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964(state)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(False)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(True)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(True)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_159, value_160, value_162, value_163, value_164, value_165)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_167 = [_Cell(item) for item in ("NumberFormat", "Collator", "PluralRules", "RelativeTimeFormat", "ListFormat", "Locale", "DisplayNames",)]
                                    value_168 = _Vector(value_167, 7)
                                    local_t2p_l78_74f2c69a00_168 = _roots.bind(_Cell(value_168))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_170 = _roots.keep(local_t2p_l78_74f2c69a00_168)
                                value_171 = value_170
                            local_t2p_l79_e582939d8a_171 = _roots.bind(_Cell(value_171))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                local_t2p_l80_57d75c6e32_172 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_174 = local_t2p_l80_57d75c6e32_172
                                        value_175 = local_t2p_l79_e582939d8a_171.get()
                                        if value_175 is None:
                                            raise PortableFault(1, None)
                                        value_176 = value_175.get()
                                        value_177 = len(value_176.cells)
                                        value_178 = int(value_177) & ((1 << 64) - 1)
                                        value_179 = float(value_178)
                                        value_180 = value_174 < value_179
                                        value_181 = value_180
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_181:
                                        break
                                    try:
                                        def value_182():
                                            nonlocal local_t2p_l80_57d75c6e32_172
                                            with _roots.heap.statement_context:
                                                value_183 = local_t2p_l77_93acd82ba8_140.get()
                                                _stmt_stack[-1].append(value_183)
                                                if value_183.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_184 = value_183._read(0)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = _Cell(value_184)
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = local_t2p_l79_e582939d8a_171.get()
                                                _stmt_stack[-1].append(value_186)
                                                if value_186 is None:
                                                    raise PortableFault(1, None)
                                                value_187 = value_186.get()
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = local_t2p_l80_57d75c6e32_172
                                                value_189 = value_188
                                                if math.isnan(value_189):
                                                    value_189 = 0
                                                elif math.isinf(value_189):
                                                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                                                else:
                                                    value_189 = int(value_189)
                                                value_190 = int(value_189) & ((1 << 64) - 1)
                                                if value_190 < 0 or value_190 >= len(value_187.cells):
                                                    raise PortableFault(1, None)
                                                value_191 = value_187.cells[value_190].get()
                                                value_192 = _Cell(value_191)
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = local_t2p_l79_e582939d8a_171.get()
                                                _stmt_stack[-1].append(value_193)
                                                if value_193 is None:
                                                    raise PortableFault(1, None)
                                                value_194 = value_193.get()
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = local_t2p_l80_57d75c6e32_172
                                                value_196 = value_195
                                                if math.isnan(value_196):
                                                    value_196 = 0
                                                elif math.isinf(value_196):
                                                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                                else:
                                                    value_196 = int(value_196)
                                                value_197 = int(value_196) & ((1 << 64) - 1)
                                                if value_197 < 0 or value_197 >= len(value_194.cells):
                                                    raise PortableFault(1, None)
                                                value_198 = value_194.cells[value_197].get()
                                                value_199 = "Intl." + value_198
                                                value_200 = _Cell(value_199)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_185, value_192, value_200)
                                        value_182()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_202():
                                            nonlocal local_t2p_l80_57d75c6e32_172
                                            try:
                                                value_203 = local_t2p_l80_57d75c6e32_172
                                                value_204 = value_203 + 1.0
                                                local_t2p_l80_57d75c6e32_172 = value_204
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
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
                            value_205 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_205)
                            if value_205.tag != 7:
                                raise PortableFault(1, None)
                            value_206 = value_205._read(0)
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("Segmenter")
                            _stmt_stack[-1].append(value_208)
                            value_209 = local_t2p_l75_8904cfc5f1_69
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell(False)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(True)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(True)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_207, value_208, value_210, value_211, value_212, value_213)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_215 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_215)
                            if value_215.tag != 7:
                                raise PortableFault(1, None)
                            value_216 = value_215._read(0)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell("DurationFormat")
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b(state)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(False)
                            _stmt_stack[-1].append(value_221)
                            value_222 = _Cell(True)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(True)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_217, value_218, value_220, value_221, value_222, value_223)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_225 = local_t2p_l77_93acd82ba8_140.get()
                            _stmt_stack[-1].append(value_225)
                            if value_225.tag != 7:
                                raise PortableFault(1, None)
                            value_226 = value_225._read(0)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = "Intl"
                            value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                            _stmt_stack[-1].append(value_232)
                            state._heap.poll()
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(False)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(False)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(True)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_227, value_230, value_233, value_234, value_235, value_236)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_238 = local_t2p_l77_93acd82ba8_140.get()
                state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value = value_238
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_239 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
                _roots.operands[0].append(value_239)
                return value_239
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

def fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261"
    with state._heap.frame(state, ()) as _roots:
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
                                value_1 = _Vector([], 0)
                                local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                            value_4 = value_3
                        value_5 = _roots.keep(Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994("", value_4))
                        local_t2p_l1_135d58562b_5 = _roots.bind(_Cell(value_5))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1_135d58562b_5)
                    value_8 = value_7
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                        value_2 = Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_1, 0.0)
                        local_t2p_l2_2f5406a576_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2_2f5406a576_2)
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

def fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = False
def fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219 = False
def fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 2.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 3.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 4.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 5.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 6.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 7.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 8.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 9.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 10.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 11.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 12.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 13.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 14.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 15.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 16.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 17.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = False
def fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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
