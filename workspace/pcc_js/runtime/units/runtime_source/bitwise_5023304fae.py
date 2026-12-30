# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_t2p_rt_bitwise_ts_signed_922____fafa39a918"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                value_3 = value_2 >= 2147483648.0
                if value_3:
                    value_5 = local_t2p_l0_f2d30b3280_0.get()
                    value_6 = value_5 - 4294967296.0
                    value_4 = value_6
                else:
                    value_7 = local_t2p_l0_f2d30b3280_0.get()
                    value_4 = value_7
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

def fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, local_t2p_l1_135d58562b_0) -> bool:
    "Generated function: fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1_135d58562b_0.get()
            value_3 = value_2.tag
            value_4 = value_3 != 8
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l1_135d58562b_0.get()
                value_7 = value_6.tag
                value_8 = value_7 != 7
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1_135d58562b_0, _leaf_result))

_linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7 = False
def fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7"
    global _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l3_4724bf89c3_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l4_683efe3e44_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4_683efe3e44_9
                if value_11:
                    value_13 = local_t2p_l2_2f5406a576_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l2_2f5406a576_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l5_b0cb50bf84_16 = value_12
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l4_683efe3e44_9
                if value_18:
                    value_20 = local_t2p_l3_4724bf89c3_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l3_4724bf89c3_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l6_67104717c4_23 = value_19
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5_b0cb50bf84_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l6_67104717c4_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("And")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5_b0cb50bf84_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l6_67104717c4_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l5_b0cb50bf84_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_39)
                local_t2p_l7_cf2c831fd4_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l6_67104717c4_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                local_t2p_l8_73d7c64049_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l7_cf2c831fd4_40
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 32) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 32) - 1)
                value_49 = local_t2p_l8_73d7c64049_44
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 32) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 32) - 1)
                value_52 = value_48 & value_51
                value_53 = int(value_52) & ((1 << 32) - 1)
                value_54 = float(value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434 = False
def fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434"
    global _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l11_3de17e38ad_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l11_3de17e38ad_9
                if value_11:
                    value_13 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l12_ce5cecb714_16 = value_12
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l11_3de17e38ad_9
                if value_18:
                    value_20 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l13_7c5e0b83ce_23 = value_19
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l12_ce5cecb714_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l13_7c5e0b83ce_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("Or")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l12_ce5cecb714_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l13_7c5e0b83ce_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l12_ce5cecb714_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_39)
                local_t2p_l14_1e0578a88a_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l13_7c5e0b83ce_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                local_t2p_l15_c11a0aeb31_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l14_1e0578a88a_40
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 32) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 32) - 1)
                value_49 = local_t2p_l15_c11a0aeb31_44
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 32) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 32) - 1)
                value_52 = value_48 | value_51
                value_53 = int(value_52) & ((1 << 32) - 1)
                value_54 = float(value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6 = False
def fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6"
    global _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l17_abcbcd630c_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l18_8601e4b9fd_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l18_8601e4b9fd_9
                if value_11:
                    value_13 = local_t2p_l16_0ee134e0ea_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l16_0ee134e0ea_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l19_4c1a73dcb3_16 = value_12
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l18_8601e4b9fd_9
                if value_18:
                    value_20 = local_t2p_l17_abcbcd630c_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l17_abcbcd630c_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l20_414de710bd_23 = value_19
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l19_4c1a73dcb3_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l20_414de710bd_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("Xor")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l19_4c1a73dcb3_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l20_414de710bd_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l19_4c1a73dcb3_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_39)
                local_t2p_l21_5df930dc86_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l20_414de710bd_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                local_t2p_l22_ac72df1520_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l21_5df930dc86_40
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 32) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 32) - 1)
                value_49 = local_t2p_l22_ac72df1520_44
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 32) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 32) - 1)
                value_52 = value_48 ^ value_51
                value_53 = int(value_52) & ((1 << 32) - 1)
                value_54 = float(value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1 = False
def fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1"
    global _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l24_80c640f929_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l25_e68f9c066f_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l25_e68f9c066f_9
                if value_11:
                    value_13 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l26_3953cfda15_16 = value_12
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l25_e68f9c066f_9
                if value_18:
                    value_20 = local_t2p_l24_80c640f929_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l24_80c640f929_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l27_bbe1d21ecf_23 = value_19
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l26_3953cfda15_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l27_bbe1d21ecf_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("Shl")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l26_3953cfda15_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l27_bbe1d21ecf_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l26_3953cfda15_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_39)
                local_t2p_l28_fa5f01525c_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l27_bbe1d21ecf_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                if 32.0 == 0.0:
                    value_45 = float('nan')
                else:
                    try:
                        value_45 = math.fmod(value_44, 32.0)
                    except ValueError:
                        value_45 = float('nan')
                local_t2p_l29_4c5d1997b2_45 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l28_fa5f01525c_40
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 32) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 32) - 1)
                value_50 = local_t2p_l29_4c5d1997b2_45
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 32) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 32) - 1)
                value_53 = value_52
                value_53 &= 31
                if value_53 >= 32:
                    value_54 = 0
                else:
                    value_54 = value_49 << value_53
                value_55 = int(value_54) & ((1 << 32) - 1)
                value_56 = float(value_55)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_57)
                value_59 = value_58
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                _stmt_stack[-1].append(value_60)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c = False
def fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c"
    global _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l31_c45a39a612_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l32_adacdc6612_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l32_adacdc6612_9
                if value_11:
                    value_13 = local_t2p_l30_f4b3324412_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l30_f4b3324412_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l33_2273933e52_16 = value_12
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l32_adacdc6612_9
                if value_18:
                    value_20 = local_t2p_l31_c45a39a612_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l31_c45a39a612_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l34_ff37ecc8ca_23 = value_19
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l33_2273933e52_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l34_ff37ecc8ca_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("Shr")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l33_2273933e52_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l34_ff37ecc8ca_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l33_2273933e52_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_39)
                local_t2p_l35_b2aa569bbd_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l34_ff37ecc8ca_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                if 32.0 == 0.0:
                    value_45 = float('nan')
                else:
                    try:
                        value_45 = math.fmod(value_44, 32.0)
                    except ValueError:
                        value_45 = float('nan')
                local_t2p_l36_817f2a98e4_45 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l35_b2aa569bbd_40
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 32) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 32) - 1)
                value_50 = local_t2p_l36_817f2a98e4_45
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 32) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 32) - 1)
                value_53 = value_52
                value_53 &= 31
                if value_53 >= 32:
                    value_54 = 0
                else:
                    value_54 = value_49 >> value_53
                value_55 = int(value_54) & ((1 << 32) - 1)
                value_56 = float(value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812 = False
def fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1):
    "Generated function: fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812"
    global _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l38_1ba6fabe56_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_8)
                    value_6 = value_9
                local_t2p_l39_f5e4bdac94_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l39_f5e4bdac94_9
                if value_11:
                    value_13 = local_t2p_l37_91a9f6584d_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l37_91a9f6584d_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l40_8779ef86a9_16 = value_12
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l39_f5e4bdac94_9
                if value_18:
                    value_20 = local_t2p_l38_1ba6fabe56_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l38_1ba6fabe56_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                local_t2p_l41_2e65edf862_23 = value_19
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l40_8779ef86a9_16
                value_26 = value_25.tag
                value_27 = value_26 == 8
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l41_2e65edf862_23
                    value_30 = value_29.tag
                    value_31 = value_30 == 8
                    value_28 = value_31
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("Sar")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l40_8779ef86a9_16
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l41_2e65edf862_23
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_32, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l40_8779ef86a9_16
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc(state, value_39)
                local_t2p_l42_cf6373f4d7_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l41_2e65edf862_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_43)
                if 32.0 == 0.0:
                    value_45 = float('nan')
                else:
                    try:
                        value_45 = math.fmod(value_44, 32.0)
                    except ValueError:
                        value_45 = float('nan')
                local_t2p_l43_afdf41e8b9_45 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l42_cf6373f4d7_40
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 31) - 1) if value_48 > 0 else -(1 << 31)
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 32) - 1)
                if value_49 >= (1 << 31):
                    value_49 -= (1 << 32)
                value_50 = local_t2p_l43_afdf41e8b9_45
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 31) - 1) if value_51 > 0 else -(1 << 31)
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 32) - 1)
                if value_52 >= (1 << 31):
                    value_52 -= (1 << 32)
                value_53 = value_52
                value_53 &= 31
                if value_53 >= 32:
                    value_54 = -1 if value_49 < 0 else 0
                else:
                    value_54 = value_49 >> value_53
                value_55 = int(value_54) & ((1 << 32) - 1)
                if value_55 >= (1 << 31):
                    value_55 -= (1 << 32)
                value_56 = float(value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf = False
def fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf(state, local_t2p_l44_98e87f3811_0):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf"
    global _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf, unit_232313f05355, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3)
                if value_4:
                    value_6 = local_t2p_l44_98e87f3811_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_5 = value_6
                else:
                    value_7 = local_t2p_l44_98e87f3811_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_8)
                    _stmt_stack[-1].append(value_9)
                    value_5 = value_9
                local_t2p_l45_43479e4ff3_9 = value_5
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l45_43479e4ff3_9
                value_12 = value_11.tag
                value_13 = value_12 == 8
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l45_43479e4ff3_9
                        if value_14.tag != 8:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec(state, value_16)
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
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l45_43479e4ff3_9
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_19)
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 32) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 32) - 1)
                value_23 = _roots.keep(~(value_22))
                value_24 = int(value_23) & ((1 << 32) - 1)
                value_25 = float(value_24)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                _stmt_stack[-1].append(value_29)
                state._heap.poll()
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
