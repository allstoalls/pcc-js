# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsString_15878____0cbde1f106 = False
def fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, local_t2p_l67_c324e1f797_0):
    "Generated function: fn_t2p_rt_core_ts_jsString_15878____0cbde1f106"
    global _linked_fn_t2p_rt_core_ts_jsString_15878____0cbde1f106, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsString_15878____0cbde1f106:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsString_15878____0cbde1f106 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l67_c324e1f797_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l67_c324e1f797_0, _leaf_result))

def fn_t2p_rt_core_ts_nameBucket_19798____a65db80f3f(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1):
    "Generated function: fn_t2p_rt_core_ts_nameBucket_19798____a65db80f3f"
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l101_11840e347f_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l102_cfdbf1cea5_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l102_cfdbf1cea5_6)
                    value_9 = value_8
                local_t2p_l103_c6600a5705_9 = value_9
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l103_c6600a5705_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l104_7e36effbcb_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l104_7e36effbcb_15
                local_t2p_l105_94afa48e74_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_19 = local_t2p_l104_7e36effbcb_15
                    value_20 = value_19 - 1.0
                    local_t2p_l106_ce297db04e_20 = value_20
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l106_ce297db04e_20
                            value_23 = value_22 >= 0.0
                            value_24 = value_23
                            if value_23:
                                value_25 = local_t2p_l106_ce297db04e_20
                                value_26 = local_t2p_l104_7e36effbcb_15
                                value_27 = value_26 - 4.0
                                value_28 = value_25 >= value_27
                                value_24 = value_28
                            value_29 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l105_94afa48e74_17
                                value_31 = value_30 * 31.0
                                value_32 = local_t2p_l103_c6600a5705_9
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                value_34 = local_t2p_l106_ce297db04e_20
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
                                value_38 = value_31 + value_37
                                local_t2p_l105_94afa48e74_17 = value_38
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
                                value_39 = local_t2p_l106_ce297db04e_20
                                value_40 = value_39 - 1.0
                                local_t2p_l106_ce297db04e_20 = value_40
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
                value_41 = local_t2p_l100_b145b592de_0.get()
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = local_t2p_l105_94afa48e74_17
                value_46 = local_t2p_l100_b145b592de_0.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                if value_52 == 0.0:
                    value_53 = float('nan')
                else:
                    try:
                        value_53 = math.fmod(value_45, value_52)
                    except ValueError:
                        value_53 = float('nan')
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_44.cells):
                    raise PortableFault(1, None)
                value_56 = value_44.cells[value_55].get()
                _roots.operands[0].append(value_56)
                return value_56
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

_linked_fn_t2p_rt_core_ts_wideRead_53708____b133122118 = False
def fn_t2p_rt_core_ts_wideRead_53708____b133122118(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_wideRead_53708____b133122118"
    global _linked_fn_t2p_rt_core_ts_wideRead_53708____b133122118, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_wideRead_53708____b133122118:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_wideRead_53708____b133122118 = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l374_9ec5c4477e_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l376_fb16f85676_7 = value_7
                _roots.scopes[-1].append(local_t2p_l376_fb16f85676_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = local_t2p_l375_d66d67585e_1.get()
                value_13 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypedElementSize_53078__7a53f9ecd9(state, value_16)
                value_18 = value_12 * value_17
                value_19 = value_11 + value_18
                local_t2p_l377_3c3776ac74_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l376_fb16f85676_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l377_3c3776ac74_19
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_word_53183____f166bd48df(state, value_22, value_24)
                local_t2p_l378_4cbf8bf8ea_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = value_29 == 1.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l378_4cbf8bf8ea_25
                        value_32 = value_31 >= 2147483648.0
                        if value_32:
                            value_34 = local_t2p_l378_4cbf8bf8ea_25
                            value_35 = value_34 - 4294967296.0
                            value_33 = value_35
                        else:
                            value_36 = local_t2p_l378_4cbf8bf8ea_25
                            value_33 = value_36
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
                value_37 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                value_40 = value_39 == 2.0
                if value_40:
                    try:
                        value_41 = local_t2p_l378_4cbf8bf8ea_25
                        return value_41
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
                value_42 = local_t2p_l376_fb16f85676_7
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l377_3c3776ac74_19
                value_45 = value_44 + 4.0
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_word_53183____f166bd48df(state, value_43, value_46)
                local_t2p_l379_bc5cb47596_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l379_bc5cb47596_47
                value_50 = value_49 >= 2147483648.0
                if value_50:
                    value_52 = -(1.0)
                    value_51 = value_52
                else:
                    value_51 = 1.0
                local_t2p_l380_2a14d53fa9_52 = value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l380_2a14d53fa9_52
                value_55 = value_54 < 0.0
                if value_55:
                    value_57 = local_t2p_l379_bc5cb47596_47
                    value_58 = value_57 - 2147483648.0
                    value_56 = value_58
                else:
                    value_59 = local_t2p_l379_bc5cb47596_47
                    value_56 = value_59
                local_t2p_l381_1f63369ed3_59 = value_56
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l381_1f63369ed3_59
                if 1048576.0 == 0.0:
                    value_62 = float('nan')
                else:
                    try:
                        value_62 = math.fmod(value_61, 1048576.0)
                    except ValueError:
                        value_62 = float('nan')
                local_t2p_l382_eec980ca0d_62 = value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_64 = local_t2p_l381_1f63369ed3_59
                value_65 = local_t2p_l382_eec980ca0d_62
                value_66 = value_64 - value_65
                if 1048576.0 == 0.0:
                    value_67 = float('nan') if value_66 == 0.0 or math.isnan(value_66) else math.copysign(float('inf'), value_66 * math.copysign(1.0, 1048576.0))
                else:
                    value_67 = value_66 / 1048576.0
                local_t2p_l383_c3ad26a57c_67 = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = local_t2p_l382_eec980ca0d_62
                value_70 = value_69 * 4294967296.0
                value_71 = local_t2p_l378_4cbf8bf8ea_25
                value_72 = value_70 + value_71
                if 4503599627370496.0 == 0.0:
                    value_73 = float('nan') if value_72 == 0.0 or math.isnan(value_72) else math.copysign(float('inf'), value_72 * math.copysign(1.0, 4503599627370496.0))
                else:
                    value_73 = value_72 / 4503599627370496.0
                local_t2p_l384_0b8bfe78f7_73 = value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l383_c3ad26a57c_67
                value_76 = value_75 == 2047.0
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l384_0b8bfe78f7_73
                        value_78 = value_77 == 0.0
                        if value_78:
                            value_80 = local_t2p_l380_2a14d53fa9_52
                            if 0.0 == 0.0:
                                value_81 = float('nan') if value_80 == 0.0 or math.isnan(value_80) else math.copysign(float('inf'), value_80 * math.copysign(1.0, 0.0))
                            else:
                                value_81 = value_80 / 0.0
                            value_79 = value_81
                        else:
                            if 0.0 == 0.0:
                                value_82 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                            else:
                                value_82 = 0.0 / 0.0
                            value_79 = value_82
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l383_c3ad26a57c_67
                value_84 = value_83 == 0.0
                if value_84:
                    value_86 = local_t2p_l380_2a14d53fa9_52
                    value_87 = local_t2p_l384_0b8bfe78f7_73
                    value_88 = value_86 * value_87
                    value_89 = -(1022.0)
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, value_90)
                    value_92 = value_88 * value_91
                    value_85 = value_92
                else:
                    value_93 = local_t2p_l380_2a14d53fa9_52
                    value_94 = local_t2p_l384_0b8bfe78f7_73
                    value_95 = 1.0 + value_94
                    value_96 = value_93 * value_95
                    value_97 = local_t2p_l383_c3ad26a57c_67
                    value_98 = value_97 - 1023.0
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, value_99)
                    value_101 = value_96 * value_100
                    value_85 = value_101
                return value_85
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30 = False
def fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30, unit_232313f05355, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30 = True
    with state._heap.frame(state, (local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l549_ee579b0f4e_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l551_4aa9d21e64_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(7, [value_9, value_11])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
                _stmt_stack[-1].append(value_16)
                local_t2p_l552_26016538c9_16 = value_16
                _roots.scopes[-1].append(local_t2p_l552_26016538c9_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l552_26016538c9_16
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l549_ee579b0f4e_0.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l550_f2642d36b1_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_20, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l552_26016538c9_16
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

_linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5 = False
def fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5"
    global _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91635__d57ed6e9e5 = True
    with state._heap.frame(state, (local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l703_80f3c30de0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing class home object for super")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
                value_9 = local_t2p_l703_80f3c30de0_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l706_09657225a7_12 = value_12
                _roots.scopes[-1].append(local_t2p_l706_09657225a7_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l706_09657225a7_12
                value_15 = value_14.tag
                value_16 = value_15 == 1
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l706_09657225a7_12
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l704_98633b8250_1.get()
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l706_09657225a7_12
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l704_98633b8250_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l705_e7f5534963_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd(state, value_23, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317 = False
def fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317"
    global _linked_fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317 = True
    with state._heap.frame(state, (local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Right-hand side of 'instanceof' is not an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("hasInstance")
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l774_f1bfee5ad1_13 = value_13
                _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l774_f1bfee5ad1_13
                value_16 = value_15.tag
                value_17 = value_16 != 0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l774_f1bfee5ad1_13
                    value_20 = value_19.tag
                    value_21 = value_20 != 1
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l774_f1bfee5ad1_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l774_f1bfee5ad1_13
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l773_25a2d54c13_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        with _roots.heap.scope_context:
                            try:
                                value_29 = local_t2p_l772_01e028b4d2_0.get()
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_30], 1)
                                local_t2p_l775_706758f197_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l775_706758f197_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_26, value_28, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l772_01e028b4d2_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a(state, value_40, value_42)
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

_linked_fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b = False
def fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, local_t2p_l880_52670afae0_0, local_t2p_l881_b4a7eb71be_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b"
    global _linked_fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b = True
    with state._heap.frame(state, (local_t2p_l880_52670afae0_0, local_t2p_l881_b4a7eb71be_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_3:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_4)
                                value_5 = _Cell(value_4)
                                _stmt_stack[-1].append(value_5)
                                value_6 = local_t2p_l881_b4a7eb71be_1.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, value_5, value_7)
                                if value_8:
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
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = value_9.tag
                                value_11 = value_10 == 1
                                value_12 = value_11
                                if not value_11:
                                    value_13 = local_t2p_l880_52670afae0_0.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = value_13.tag
                                    value_15 = value_14 == 0
                                    value_12 = value_15
                                if value_12:
                                    try:
                                        value_16 = local_t2p_l881_b4a7eb71be_1.get()
                                        value_17 = value_16.tag
                                        value_18 = value_17 == 1
                                        value_19 = value_18
                                        if not value_18:
                                            value_20 = local_t2p_l881_b4a7eb71be_1.get()
                                            value_21 = value_20.tag
                                            value_22 = value_21 == 0
                                            value_19 = value_22
                                        return value_19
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
                                value_23 = local_t2p_l881_b4a7eb71be_1.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = value_23.tag
                                value_25 = value_24 == 1
                                value_26 = value_25
                                if not value_25:
                                    value_27 = local_t2p_l881_b4a7eb71be_1.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = value_27.tag
                                    value_29 = value_28 == 0
                                    value_26 = value_29
                                if value_26:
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
                                value_30 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = value_30.tag
                                value_32 = value_31 == 2
                                if value_32:
                                    _stmt_stack.append([])
                                    try:
                                        value_33 = local_t2p_l880_52670afae0_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33.tag != 2:
                                            raise PortableFault(1, None)
                                        value_34 = value_33._read(0)
                                        if value_34:
                                            value_35 = 1.0
                                        else:
                                            value_35 = 0.0
                                        value_36 = value_35
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        state._heap.poll()
                                        local_t2p_l880_52670afae0_0.value = value_37
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l881_b4a7eb71be_1.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = value_38.tag
                                value_40 = value_39 == 2
                                if value_40:
                                    _stmt_stack.append([])
                                    try:
                                        value_41 = local_t2p_l881_b4a7eb71be_1.get()
                                        _stmt_stack[-1].append(value_41)
                                        if value_41.tag != 2:
                                            raise PortableFault(1, None)
                                        value_42 = value_41._read(0)
                                        if value_42:
                                            value_43 = 1.0
                                        else:
                                            value_43 = 0.0
                                        value_44 = value_43
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        state._heap.poll()
                                        local_t2p_l881_b4a7eb71be_1.value = value_45
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = value_46.tag
                                value_48 = value_47 == 3
                                value_49 = value_48
                                if value_48:
                                    value_50 = local_t2p_l881_b4a7eb71be_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = value_50.tag
                                    value_52 = value_51 == 4
                                    value_49 = value_52
                                if value_49:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l881_b4a7eb71be_1.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_54)
                                        value_56 = value_55
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                        _stmt_stack[-1].append(value_57)
                                        state._heap.poll()
                                        local_t2p_l881_b4a7eb71be_1.value = value_57
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = value_58.tag
                                value_60 = value_59 == 4
                                value_61 = value_60
                                if value_60:
                                    value_62 = local_t2p_l881_b4a7eb71be_1.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = value_62.tag
                                    value_64 = value_63 == 3
                                    value_61 = value_64
                                if value_61:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l880_52670afae0_0.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_66)
                                        value_68 = value_67
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        state._heap.poll()
                                        local_t2p_l880_52670afae0_0.value = value_69
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = value_70.tag
                                value_72 = value_71 == 8
                                value_73 = value_72
                                if not value_72:
                                    value_74 = local_t2p_l881_b4a7eb71be_1.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = value_74.tag
                                    value_76 = value_75 == 8
                                    value_73 = value_76
                                if value_73:
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l880_52670afae0_0.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = value_77.tag
                                        value_79 = value_78 == 7
                                        value_80 = value_79
                                        if not value_79:
                                            value_81 = local_t2p_l881_b4a7eb71be_1.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = value_81.tag
                                            value_83 = value_82 == 7
                                            value_80 = value_83
                                        if value_80:
                                            def value_84():
                                                with _roots.heap.statement_context:
                                                    value_85 = local_t2p_l880_52670afae0_0.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = value_85.tag
                                                    value_87 = value_86 == 7
                                                    if value_87:
                                                        with _roots.heap.statement_context:
                                                            value_88 = local_t2p_l880_52670afae0_0.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell(value_88)
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = _Cell("default")
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_89, value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            local_t2p_l880_52670afae0_0.value = value_91
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l881_b4a7eb71be_1.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell("default")
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_93, value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            local_t2p_l881_b4a7eb71be_1.value = value_95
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
                                            value_84()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l880_52670afae0_0.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = local_t2p_l881_b4a7eb71be_1.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3(state, value_97, value_99)
                                        value_101 = value_100 == 0.0
                                        return value_101
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l880_52670afae0_0.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = value_102.tag
                                value_104 = value_103 == 7
                                value_105 = value_104
                                if value_104:
                                    value_106 = local_t2p_l881_b4a7eb71be_1.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = value_106.tag
                                    value_108 = value_107 != 7
                                    value_105 = value_108
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = local_t2p_l880_52670afae0_0.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell("default")
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_110, value_111)
                                        _stmt_stack[-1].append(value_112)
                                        local_t2p_l880_52670afae0_0.value = value_112
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l881_b4a7eb71be_1.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = value_113.tag
                                value_115 = value_114 == 7
                                value_116 = value_115
                                if value_115:
                                    value_117 = local_t2p_l880_52670afae0_0.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = value_117.tag
                                    value_119 = value_118 != 7
                                    value_116 = value_119
                                if value_116:
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l881_b4a7eb71be_1.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell("default")
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_121, value_122)
                                        _stmt_stack[-1].append(value_123)
                                        local_t2p_l881_b4a7eb71be_1.value = value_123
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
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
                                return False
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

_linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131 = False
def fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, local_t2p_l891_d1382abcb2_0):
    "Generated function: fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131"
    global _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131 = True
    with state._heap.frame(state, (local_t2p_l891_d1382abcb2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l892_9fa616feda_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l892_9fa616feda_1
                            value_4 = state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3.get()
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
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l892_9fa616feda_1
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
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                value_19 = local_t2p_l891_d1382abcb2_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l892_9fa616feda_1
                                        value_24 = value_23
                                        if math.isnan(value_24):
                                            value_24 = 0
                                        elif math.isinf(value_24):
                                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                        else:
                                            value_24 = int(value_24)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        if value_25 < 0 or value_25 >= len(value_22.cells):
                                            raise PortableFault(1, None)
                                        value_26 = value_22.cells[value_25].get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                        _roots.operands[0].append(value_28)
                                        return value_28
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
                                value_29 = local_t2p_l892_9fa616feda_1
                                value_30 = value_29 + 1.0
                                local_t2p_l892_9fa616feda_1 = value_30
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
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l891_d1382abcb2_0.get()
                value_33 = "Symbol." + value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, value_31, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l893_e4f1de5e53_36 = value_36
                _roots.scopes[-1].append(local_t2p_l893_e4f1de5e53_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = state.global_t2p_rt_core_ts_wellKnownSymbols_115564___43dfbfdcf3.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l891_d1382abcb2_0.get()
                        value_41 = local_t2p_l893_e4f1de5e53_36
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11545_4963dfbad3(value_40, value_41)
                        local_t2p_l894_2801a66eb1_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l894_2801a66eb1_42)
                    value_45 = value_44
                value_46 = value_39.capacity
                try:
                    value_39.cells.append(_Cell(value_45))
                    value_47 = len(value_39.cells)
                    value_39.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                    if value_39.capacity != value_46:
                        value_39.owner = object()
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
                value_48 = local_t2p_l893_e4f1de5e53_36
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b = False
def fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b(state):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b"
    global _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122211____426053179b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(0.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_73e301235121.fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_73e301235121.fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_symbolCall_120062____eed989b8da), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l920_69fd72e8f7_9 = _roots.bind(_Cell(value_9))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l920_69fd72e8f7_9.get()
                            state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6.value = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l920_69fd72e8f7_9.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = value_12.tag
                            value_14 = value_13 == 7
                            if value_14:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_15 = local_t2p_l920_69fd72e8f7_9.get()
                                        _stmt_stack[-1].append(value_15)
                                        if value_15.tag != 7:
                                            raise PortableFault(1, None)
                                        value_16 = value_15._read(0)
                                        _stmt_stack[-1].append(value_16)
                                        value_17 = _Cell(value_16)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell("for")
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell("for")
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_20)
                                        def value_21():
                                            def invoke(argument0, argument1):
                                                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_21()
                                            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35), (state, ))
                                        value_22 = _roots.keep(value_21())
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_19, value_20, value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(False)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(True)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(True)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_17, value_18, value_25, value_26, value_27, value_28)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l920_69fd72e8f7_9.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30.tag != 7:
                                            raise PortableFault(1, None)
                                        value_31 = value_30._read(0)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_35)
                                        def value_36():
                                            def invoke(argument0, argument1):
                                                return unit_232313f05355.fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_36()
                                            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1), (state, ))
                                        value_37 = _roots.keep(value_36())
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_34, value_35, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(False)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(True)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(True)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_32, value_33, value_40, value_41, value_42, value_43)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_45 = local_t2p_l920_69fd72e8f7_9.get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45.tag != 7:
                                            raise PortableFault(1, None)
                                        value_46 = value_45._read(0)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell("prototype")
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(False)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(False)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_47, value_48, value_52, value_53, value_54, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_57():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_58 = [_Cell(item) for item in ("asyncIterator", "hasInstance", "isConcatSpreadable", "iterator", "match", "matchAll", "replace", "search", "species", "split", "toPrimitive", "toStringTag", "unscopables", "dispose", "asyncDispose",)]
                                                    value_59 = _Vector(value_58, 15)
                                                    local_t2p_l921_7b8cf40a5a_59 = _roots.bind(_Cell(value_59))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_61 = _roots.keep(local_t2p_l921_7b8cf40a5a_59)
                                                value_62 = value_61
                                            return value_62
                                        value_63 = _roots.keep(value_57())
                                        local_t2p_l922_ec6882db8b_63 = _roots.bind(_Cell(value_63))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_65():
                                            try:
                                                local_t2p_l923_8eaca52f49_65 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_67 = local_t2p_l923_8eaca52f49_65
                                                        value_68 = local_t2p_l922_ec6882db8b_63.get()
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_69 = value_68.get()
                                                        value_70 = len(value_69.cells)
                                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                                        value_72 = float(value_71)
                                                        value_73 = value_67 < value_72
                                                        value_74 = value_73
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_74:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l920_69fd72e8f7_9.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            if value_75.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_75._read(0)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = local_t2p_l922_ec6882db8b_63.get()
                                                            _stmt_stack[-1].append(value_78)
                                                            if value_78 is None:
                                                                raise PortableFault(1, None)
                                                            value_79 = value_78.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = local_t2p_l923_8eaca52f49_65
                                                            value_81 = value_80
                                                            if math.isnan(value_81):
                                                                value_81 = 0
                                                            elif math.isinf(value_81):
                                                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                            else:
                                                                value_81 = int(value_81)
                                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                                                raise PortableFault(1, None)
                                                            value_83 = value_79.cells[value_82].get()
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = local_t2p_l922_ec6882db8b_63.get()
                                                            _stmt_stack[-1].append(value_85)
                                                            if value_85 is None:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = local_t2p_l923_8eaca52f49_65
                                                            value_88 = value_87
                                                            if math.isnan(value_88):
                                                                value_88 = 0
                                                            elif math.isinf(value_88):
                                                                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                                            else:
                                                                value_88 = int(value_88)
                                                            value_89 = int(value_88) & ((1 << 64) - 1)
                                                            if value_89 < 0 or value_89 >= len(value_86.cells):
                                                                raise PortableFault(1, None)
                                                            value_90 = value_86.cells[value_89].get()
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(False)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(False)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(False)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_77, value_84, value_93, value_94, value_95, value_96)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_98 = local_t2p_l923_8eaca52f49_65
                                                            value_99 = value_98 + 1.0
                                                            local_t2p_l923_8eaca52f49_65 = value_99
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_65()
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = local_t2p_l920_69fd72e8f7_9.get()
                                        _stmt_stack[-1].append(value_100)
                                        if value_100.tag != 7:
                                            raise PortableFault(1, None)
                                        value_101 = value_100._read(0)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell("Symbol")
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_102, value_103)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            value_105 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell("constructor")
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l920_69fd72e8f7_9.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(True)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_106, value_107, value_109, value_110, value_111, value_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("toString")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell("toString")
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(0.0)
                            _stmt_stack[-1].append(value_118)
                            def value_119():
                                def invoke(argument0, argument1):
                                    return unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToString_121765____ea60c83589(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_119()
                                return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToString_121765____ea60c83589, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToString_121765____ea60c83589), (state, ))
                            value_120 = _roots.keep(value_119())
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_117, value_118, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(False)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(True)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(True)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_115, value_116, value_123, value_124, value_125, value_126)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_128 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(0.0)
                            _stmt_stack[-1].append(value_132)
                            def value_133():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolValueOf_121540____fe28a629ff(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_133()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolValueOf_121540____fe28a629ff, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolValueOf_121540____fe28a629ff), (state, ))
                            value_134 = _roots.keep(value_133())
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_131, value_132, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(False)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(True)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_129, value_130, value_137, value_138, value_139, value_140)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell("description")
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell("get description")
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(0.0)
                            _stmt_stack[-1].append(value_146)
                            def value_147():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_147()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951), (state, ))
                            value_148 = _roots.keep(value_147())
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_145, value_146, value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_152)
                            state._heap.poll()
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(False)
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_143, value_144, value_151, value_153, value_154)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_156 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell("toPrimitive")
                            _stmt_stack[-1].append(value_158)
                            value_159 = fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("[Symbol.toPrimitive]")
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(1.0)
                            _stmt_stack[-1].append(value_162)
                            def value_163():
                                def invoke(argument0, argument1):
                                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_163()
                                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784), (state, ))
                            value_164 = _roots.keep(value_163())
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_161, value_162, value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(False)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(False)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(True)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_157, value_160, value_167, value_168, value_169, value_170)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_172 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_174)
                            value_175 = fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = "Symbol"
                            value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                            _stmt_stack[-1].append(value_178)
                            state._heap.poll()
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(False)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(False)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(True)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_173, value_176, value_179, value_180, value_181, value_182)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_184 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell("Symbol.prototype")
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_185, value_186)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_188 = state.global_t2p_rt_core_ts_symbolGlobalCache_115711__5b5030eeb6.get()
                _roots.operands[0].append(value_188)
                return value_188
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

_linked_fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c = False
def fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c(state, local_t2p_l1001_6a48753693_0, local_t2p_l1002_a29de88e82_1):
    "Generated function: fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c"
    global _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132013____7f94f8d53c = True
    with state._heap.frame(state, (local_t2p_l1001_6a48753693_0, local_t2p_l1002_a29de88e82_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1002_a29de88e82_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1003_db9667e87b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1003_db9667e87b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1003_db9667e87b_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.ownKeys called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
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
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1003_db9667e87b_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_16)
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

_linked_fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00 = False
def fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00(state, local_t2p_l1017_9476119c8e_0, local_t2p_l1018_14cb2ba68c_1):
    "Generated function: fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00"
    global _linked_fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00 = True
    with state._heap.frame(state, (local_t2p_l1017_9476119c8e_0, local_t2p_l1018_14cb2ba68c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1017_9476119c8e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Boolean construction needs an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
                value_8 = None
                try:
                    value_10 = local_t2p_l1017_9476119c8e_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                state._heap.poll()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1018_14cb2ba68c_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(21, [value_19])
                _stmt_stack[-1].append(value_20)
                if value_8 is not None:
                    raise value_8
                value_9._cell(5).value = _storage._store_1ace6f09ebc9cd(value_9._cell(5).value, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                state._heap.poll()
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f = False
def fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f(state, local_t2p_l1098_5d247c8d0c_0):
    "Generated function: fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f"
    global _linked_fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f = True
    with state._heap.frame(state, (local_t2p_l1098_5d247c8d0c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1098_5d247c8d0c_0.get()
                value_3 = local_t2p_l1098_5d247c8d0c_0.get()
                value_4 = value_2 != value_3
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1098_5d247c8d0c_0.get()
                    if 0.0 == 0.0:
                        value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_7 = 1.0 / 0.0
                    value_8 = value_6 == value_7
                    value_5 = value_8
                value_9 = value_5
                if not value_5:
                    value_10 = local_t2p_l1098_5d247c8d0c_0.get()
                    value_11 = -(1.0)
                    if 0.0 == 0.0:
                        value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                    else:
                        value_12 = value_11 / 0.0
                    value_13 = value_10 == value_12
                    value_9 = value_13
                value_14 = value_9
                if not value_9:
                    value_15 = local_t2p_l1098_5d247c8d0c_0.get()
                    if 1.0 == 0.0:
                        value_16 = float('nan')
                    else:
                        try:
                            value_16 = math.fmod(value_15, 1.0)
                        except ValueError:
                            value_16 = float('nan')
                    value_17 = value_16 != 0.0
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1098_5d247c8d0c_0.get()
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_21)
                        local_t2p_l1099_8ad209721c_22 = value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1099_8ad209721c_22
                        value_27 = "The number " + value_26
                        value_28 = value_27 + " cannot be converted to a BigInt because it is not an integer"
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_25, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_31)
                        _stmt_stack[-1].append(value_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_33)
                        state._heap.poll()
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
                value_34 = local_t2p_l1098_5d247c8d0c_0.get()
                value_35 = value_34 > 9007199254740992.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l1098_5d247c8d0c_0.get()
                    value_38 = -(9007199254740992.0)
                    value_39 = value_37 < value_38
                    value_36 = value_39
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_40 = _Cell("t2p: BigInt of a number beyond 2^53 is not translated yet")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_42)
                        state._heap.poll()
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
                value_43 = local_t2p_l1098_5d247c8d0c_0.get()
                value_44 = value_43 == 0.0
                if value_44:
                    value_45 = 0.0
                else:
                    value_46 = local_t2p_l1098_5d247c8d0c_0.get()
                    value_45 = value_46
                value_47 = value_45
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_49)
                local_t2p_l1100_f951e1fb31_50 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1100_f951e1fb31_50
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb(state, value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1100_f951e1fb31_50
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_73e301235121.fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb(state, value_55, value_59)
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

_linked_fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97 = False
def fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97(state, local_t2p_l1109_d7d3661532_0, local_t2p_l1110_fb1984120f_1):
    "Generated function: fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97"
    global _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97 = True
    with state._heap.frame(state, (local_t2p_l1109_d7d3661532_0, local_t2p_l1110_fb1984120f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1109_d7d3661532_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("BigInt.prototype.toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84(state, value_4, value_5)
                local_t2p_l1111_d7942d751b_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1110_fb1984120f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1112_37cf3d75dc_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1112_37cf3d75dc_11)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1113_b2a2107126_12 = 10.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1112_37cf3d75dc_11
                value_15 = value_14.tag
                value_16 = value_15 != 0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1112_37cf3d75dc_11
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_18)
                        local_t2p_l1114_b0fac9944d_19 = value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1114_b0fac9944d_19
                        value_22 = local_t2p_l1114_b0fac9944d_19
                        value_23 = value_21 != value_22
                        if value_23:
                            value_24 = 0.0
                        else:
                            value_25 = local_t2p_l1114_b0fac9944d_19
                            value_26 = local_t2p_l1114_b0fac9944d_19
                            if 1.0 == 0.0:
                                value_27 = float('nan')
                            else:
                                try:
                                    value_27 = math.fmod(value_26, 1.0)
                                except ValueError:
                                    value_27 = float('nan')
                            value_28 = value_25 - value_27
                            value_24 = value_28
                        local_t2p_l1113_b2a2107126_12 = value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1113_b2a2107126_12
                        value_30 = value_29 < 2.0
                        value_31 = value_30
                        if not value_30:
                            value_32 = local_t2p_l1113_b2a2107126_12
                            value_33 = value_32 > 36.0
                            value_31 = value_33
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("toString() radix argument must be between 2 and 36")
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_38)
                                _stmt_stack[-1].append(value_39)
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
                value_40 = local_t2p_l1113_b2a2107126_12
                value_41 = value_40 == 10.0
                if value_41:
                    try:
                        value_42 = local_t2p_l1111_d7942d751b_6
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _roots.operands[0].append(value_44)
                        return value_44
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
                value_45 = local_t2p_l1111_d7942d751b_6
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2(state, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1115_dbd1b89ee8_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = _Vector([], 0)
                        local_t2p_l1116_2736728410_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l1116_2736728410_49)
                    value_52 = value_51
                local_t2p_l1117_af23be2dfd_52 = value_52
                _roots.scopes[-1].append(local_t2p_l1117_af23be2dfd_52)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_54 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_55 = _Vector([], 0)
                                            local_t2p_l1118_aebb9bd0d5_55 = _roots.bind(_Cell(value_55))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_57 = _roots.keep(local_t2p_l1118_aebb9bd0d5_55)
                                        value_58 = value_57
                                    local_t2p_l1119_a7f4635d43_58 = _roots.bind(_Cell(value_58))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l1120_c39107b961_59 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l1121_bb05cbfa67_60 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_62 = local_t2p_l1121_bb05cbfa67_60
                                                value_63 = local_t2p_l1115_dbd1b89ee8_47.get()
                                                if value_63 is None:
                                                    raise PortableFault(1, None)
                                                value_64 = value_63.get()
                                                value_65 = len(value_64.cells)
                                                value_66 = int(value_65) & ((1 << 64) - 1)
                                                value_67 = float(value_66)
                                                value_68 = value_62 < value_67
                                                value_69 = value_68
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_69:
                                                break
                                            try:
                                                def value_70():
                                                    nonlocal local_t2p_l1111_d7942d751b_6, local_t2p_l1113_b2a2107126_12, local_t2p_l1120_c39107b961_59, local_t2p_l1121_bb05cbfa67_60
                                                    try:
                                                        value_71 = local_t2p_l1120_c39107b961_59
                                                        value_72 = value_71 * 10.0
                                                        value_73 = local_t2p_l1115_dbd1b89ee8_47.get()
                                                        if value_73 is None:
                                                            raise PortableFault(1, None)
                                                        value_74 = value_73.get()
                                                        value_75 = local_t2p_l1121_bb05cbfa67_60
                                                        value_76 = value_75
                                                        if math.isnan(value_76):
                                                            value_76 = 0
                                                        elif math.isinf(value_76):
                                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                                        else:
                                                            value_76 = int(value_76)
                                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                                        if value_77 < 0 or value_77 >= len(value_74.cells):
                                                            raise PortableFault(1, None)
                                                        value_78 = value_74.cells[value_77].get()
                                                        value_79 = value_72 + value_78
                                                        local_t2p_l1122_b3c1f89f72_79 = value_79
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_81 = local_t2p_l1122_b3c1f89f72_79
                                                        value_82 = local_t2p_l1122_b3c1f89f72_79
                                                        value_83 = local_t2p_l1113_b2a2107126_12
                                                        if value_83 == 0.0:
                                                            value_84 = float('nan')
                                                        else:
                                                            try:
                                                                value_84 = math.fmod(value_82, value_83)
                                                            except ValueError:
                                                                value_84 = float('nan')
                                                        value_85 = value_81 - value_84
                                                        value_86 = local_t2p_l1113_b2a2107126_12
                                                        if value_86 == 0.0:
                                                            value_87 = float('nan') if value_85 == 0.0 or math.isnan(value_85) else math.copysign(float('inf'), value_85 * math.copysign(1.0, value_86))
                                                        else:
                                                            value_87 = value_85 / value_86
                                                        local_t2p_l1123_ac5b5e871f_87 = value_87
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_89 = local_t2p_l1122_b3c1f89f72_79
                                                        value_90 = local_t2p_l1113_b2a2107126_12
                                                        if value_90 == 0.0:
                                                            value_91 = float('nan')
                                                        else:
                                                            try:
                                                                value_91 = math.fmod(value_89, value_90)
                                                            except ValueError:
                                                                value_91 = float('nan')
                                                        local_t2p_l1120_c39107b961_59 = value_91
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_92 = local_t2p_l1119_a7f4635d43_58.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        if value_92 is None:
                                                            raise PortableFault(1, None)
                                                        value_93 = value_92.get()
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = len(value_93.cells)
                                                        value_95 = int(value_94) & ((1 << 64) - 1)
                                                        value_96 = float(value_95)
                                                        value_97 = value_96 > 0.0
                                                        value_98 = value_97
                                                        if not value_97:
                                                            value_99 = local_t2p_l1123_ac5b5e871f_87
                                                            value_100 = value_99 != 0.0
                                                            value_98 = value_100
                                                        if value_98:
                                                            with _roots.heap.statement_context:
                                                                value_101 = local_t2p_l1119_a7f4635d43_58.get()
                                                                _stmt_stack[-1].append(value_101)
                                                                if value_101 is None:
                                                                    raise PortableFault(1, None)
                                                                value_102 = value_101.get()
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = local_t2p_l1123_ac5b5e871f_87
                                                                value_104 = value_102.capacity
                                                                try:
                                                                    value_102.cells.append(_Cell(value_103))
                                                                    value_105 = len(value_102.cells)
                                                                    value_102.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                                                    if value_102.capacity != value_104:
                                                                        value_102.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_70()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_106():
                                                    nonlocal local_t2p_l1111_d7942d751b_6, local_t2p_l1113_b2a2107126_12, local_t2p_l1120_c39107b961_59, local_t2p_l1121_bb05cbfa67_60
                                                    try:
                                                        value_107 = local_t2p_l1121_bb05cbfa67_60
                                                        value_108 = value_107 + 1.0
                                                        local_t2p_l1121_bb05cbfa67_60 = value_108
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_106()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l1117_af23be2dfd_52
                                    if value_109 is None:
                                        raise PortableFault(1, None)
                                    value_110 = value_109.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l1120_c39107b961_59
                                    value_112 = value_111 < 10.0
                                    if value_112:
                                        value_114 = local_t2p_l1120_c39107b961_59
                                        value_115 = 48.0 + value_114
                                        value_113 = value_115
                                    else:
                                        value_116 = local_t2p_l1120_c39107b961_59
                                        value_117 = 87.0 + value_116
                                        value_113 = value_117
                                    value_118 = value_110.capacity
                                    try:
                                        value_110.cells.append(_Cell(value_113))
                                        value_119 = len(value_110.cells)
                                        value_110.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                                        if value_110.capacity != value_118:
                                            value_110.owner = object()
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
                                    value_120 = local_t2p_l1119_a7f4635d43_58.get()
                                    _stmt_stack[-1].append(value_120)
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = len(value_121.cells)
                                    value_123 = int(value_122) & ((1 << 64) - 1)
                                    value_124 = float(value_123)
                                    value_125 = value_124 == 0.0
                                    if value_125:
                                        def value_126():
                                            nonlocal local_t2p_l1111_d7942d751b_6, local_t2p_l1113_b2a2107126_12, local_t2p_l1120_c39107b961_59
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
                                        value_126()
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
                                    value_127 = local_t2p_l1119_a7f4635d43_58.get()
                                    local_t2p_l1115_dbd1b89ee8_47.value = value_127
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
                with _roots.heap.scope_context:
                    try:
                        value_128 = _Vector([], 0)
                        local_t2p_l1124_23445257a5_128 = _roots.bind(_Cell(value_128))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l1124_23445257a5_128)
                    value_131 = value_130
                local_t2p_l1125_d5b13939e9_131 = value_131
                _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l1111_d7942d751b_6
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb(state, value_134)
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l1125_d5b13939e9_131
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = value_137.capacity
                        try:
                            value_137.cells.append(_Cell(45.0))
                            value_139 = len(value_137.cells)
                            value_137.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                            if value_137.capacity != value_138:
                                value_137.owner = object()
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
                    value_140 = local_t2p_l1117_af23be2dfd_52
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140.get()
                    value_142 = len(value_141.cells)
                    value_143 = int(value_142) & ((1 << 64) - 1)
                    value_144 = float(value_143)
                    value_145 = value_144 - 1.0
                    local_t2p_l1126_0bb08889cf_145 = value_145
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_147 = local_t2p_l1126_0bb08889cf_145
                            value_148 = value_147 >= 0.0
                            value_149 = value_148
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_149:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l1125_d5b13939e9_131
                                if value_150 is None:
                                    raise PortableFault(1, None)
                                value_151 = value_150.get()
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l1117_af23be2dfd_52
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l1126_0bb08889cf_145
                                value_155 = value_154
                                if math.isnan(value_155):
                                    value_155 = 0
                                elif math.isinf(value_155):
                                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                else:
                                    value_155 = int(value_155)
                                value_156 = int(value_155) & ((1 << 64) - 1)
                                if value_156 < 0 or value_156 >= len(value_153.cells):
                                    raise PortableFault(1, None)
                                value_157 = value_153.cells[value_156].get()
                                value_158 = value_151.capacity
                                try:
                                    value_151.cells.append(_Cell(value_157))
                                    value_159 = len(value_151.cells)
                                    value_151.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                    if value_151.capacity != value_158:
                                        value_151.owner = object()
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
                                value_160 = local_t2p_l1126_0bb08889cf_145
                                value_161 = value_160 - 1.0
                                local_t2p_l1126_0bb08889cf_145 = value_161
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
                value_162 = local_t2p_l1125_d5b13939e9_131
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = 0.0
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                value_166 = local_t2p_l1125_d5b13939e9_131
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = len(value_167.cells)
                value_169 = int(value_168) & ((1 << 64) - 1)
                value_170 = float(value_169)
                value_171 = value_170
                if math.isnan(value_171):
                    value_171 = 0
                elif math.isinf(value_171):
                    value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                else:
                    value_171 = int(value_171)
                value_172 = int(value_171) & ((1 << 64) - 1)
                if value_165 < 0 or value_172 < value_165 or value_172 > len(value_163.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_173 = _roots.keep(bytearray())
                for value_174 in range(value_165, value_172):
                    value_175 = _roots.keep(value_163.cells[value_174].get())
                    if not (0 <= value_175 <= 65535) or int(value_175) != value_175:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_176 = int(value_175)
                    value_173.append(value_176 & 255)
                    value_173.append(value_176 >> 8)
                try:
                    value_177 = value_173.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_178 = value_177
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                _stmt_stack[-1].append(value_179)
                _roots.operands[0].append(value_179)
                return value_179
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55 = False
def fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state):
    "Generated function: fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55"
    global _linked_fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Maximum BigInt size exceeded")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6 = False
def fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6(state, local_t2p_l1159_12f04476ea_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6"
    global _linked_fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6, unit_524762336638, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6 = True
    with state._heap.frame(state, (local_t2p_l1159_12f04476ea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1159_12f04476ea_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____4002a2da9f.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_3, value_7)
                value_9 = value_8 > 0.0
                if value_9:
                    try:
                        value_10 = -(1.0)
                        return value_10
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
                local_t2p_l1160_6c8c034605_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_12 = local_t2p_l1159_12f04476ea_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_14 = len(value_13.cells)
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    value_16 = float(value_15)
                    value_17 = value_16 - 1.0
                    local_t2p_l1161_eed74e8b28_17 = value_17
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l1161_eed74e8b28_17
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
                                value_22 = local_t2p_l1160_6c8c034605_10
                                value_23 = value_22 * 65536.0
                                value_24 = local_t2p_l1159_12f04476ea_0.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l1161_eed74e8b28_17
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
                                value_30 = value_23 + value_29
                                local_t2p_l1160_6c8c034605_10 = value_30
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
                                value_31 = local_t2p_l1161_eed74e8b28_17
                                value_32 = value_31 - 1.0
                                local_t2p_l1161_eed74e8b28_17 = value_32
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
                value_33 = local_t2p_l1160_6c8c034605_10
                return value_33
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

_linked_fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9 = False
def fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1):
    "Generated function: fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9"
    global _linked_fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9 = True
    with state._heap.frame(state, (local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: the RegExp source runtime has not been linked")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b = False
def fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b(state, local_t2p_l1278_68996767a6_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b"
    global _linked_fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b = True
    with state._heap.frame(state, (local_t2p_l1278_68996767a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1278_68996767a6_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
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
                value_5 = local_t2p_l1278_68996767a6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("match")
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1279_3218deda96_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1279_3218deda96_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1279_3218deda96_10
                value_13 = value_12.tag
                value_14 = value_13 != 0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1279_3218deda96_10
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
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
                value_18 = local_t2p_l1278_68996767a6_0.get()
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                value_22 = _storage._read_tag_1ace6f09ebc9cd(value_21, None)
                value_23 = value_22 == 22
                return value_23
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

_linked_fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25 = False
def fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, local_t2p_l1297_92a6578337_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25"
    global _linked_fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25 = True
    with state._heap.frame(state, (local_t2p_l1297_92a6578337_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1297_92a6578337_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_3)
                local_t2p_l1298_908198bfe8_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1298_908198bfe8_4
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 == value_7
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l1298_908198bfe8_4
                    value_11 = -(1.0)
                    if 0.0 == 0.0:
                        value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                    else:
                        value_12 = value_11 / 0.0
                    value_13 = value_10 == value_12
                    value_9 = value_13
                if value_9:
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
                value_14 = local_t2p_l1298_908198bfe8_4
                if 4294967296.0 == 0.0:
                    value_15 = float('nan')
                else:
                    try:
                        value_15 = math.fmod(value_14, 4294967296.0)
                    except ValueError:
                        value_15 = float('nan')
                local_t2p_l1299_edf5fcfe9a_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1299_edf5fcfe9a_15
                value_18 = value_17 == 0.0
                if value_18:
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
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1299_edf5fcfe9a_15
                value_20 = value_19 < 0.0
                if value_20:
                    value_22 = local_t2p_l1299_edf5fcfe9a_15
                    value_23 = value_22 + 4294967296.0
                    value_21 = value_23
                else:
                    value_24 = local_t2p_l1299_edf5fcfe9a_15
                    value_21 = value_24
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_substitution_174199____1810645909(state, local_t2p_l1435_bc94475ec9_0, local_t2p_l1436_130cf73c22_1, local_t2p_l1437_9a268fad33_2, local_t2p_l1438_abc0c0ef06_3, local_t2p_l1439_1cd52adf1f_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_substitution_174199____1810645909"
    with state._heap.frame(state, (local_t2p_l1435_bc94475ec9_0, local_t2p_l1436_130cf73c22_1, local_t2p_l1437_9a268fad33_2, local_t2p_l1438_abc0c0ef06_3, local_t2p_l1439_1cd52adf1f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l1437_9a268fad33_2.get()
                value_7 = local_t2p_l1435_bc94475ec9_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_6 + value_11
                local_t2p_l1440_c582685831_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1441_1104785d51_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l1441_1104785d51_13
                            value_16 = local_t2p_l1438_abc0c0ef06_3.get()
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
                            try:
                                value_23 = local_t2p_l1438_abc0c0ef06_3.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l1441_1104785d51_13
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
                                local_t2p_l1442_929abd217e_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l1442_929abd217e_28
                                value_31 = value_30 == 36.0
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l1441_1104785d51_13
                                    value_34 = value_33 + 1.0
                                    value_35 = local_t2p_l1438_abc0c0ef06_3.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = len(value_36.cells)
                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                    value_39 = float(value_38)
                                    value_40 = value_34 < value_39
                                    value_32 = value_40
                                if value_32:
                                    try:
                                        value_41 = local_t2p_l1438_abc0c0ef06_3.get()
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        value_43 = local_t2p_l1441_1104785d51_13
                                        value_44 = value_43 + 1.0
                                        value_45 = value_44
                                        if math.isnan(value_45):
                                            value_45 = 0
                                        elif math.isinf(value_45):
                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                        else:
                                            value_45 = int(value_45)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        if value_46 < 0 or value_46 >= len(value_42.cells):
                                            raise PortableFault(1, None)
                                        value_47 = value_42.cells[value_46].get()
                                        local_t2p_l1443_15e02f24ea_47 = value_47
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l1443_15e02f24ea_47
                                        value_50 = value_49 == 36.0
                                        if value_50:
                                            def value_51():
                                                nonlocal local_t2p_l1440_c582685831_12, local_t2p_l1441_1104785d51_13, local_t2p_l1442_929abd217e_28, local_t2p_l1443_15e02f24ea_47
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l1439_1cd52adf1f_4.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    if value_52 is None:
                                                        raise PortableFault(1, None)
                                                    value_53 = value_52.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = value_53.capacity
                                                    try:
                                                        value_53.cells.append(_Cell(36.0))
                                                        value_55 = len(value_53.cells)
                                                        value_53.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                                        if value_53.capacity != value_54:
                                                            value_53.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_56 = local_t2p_l1441_1104785d51_13
                                                    value_57 = value_56 + 1.0
                                                    local_t2p_l1441_1104785d51_13 = value_57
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
                                            value_51()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l1443_15e02f24ea_47
                                        value_59 = value_58 == 38.0
                                        if value_59:
                                            def value_60():
                                                nonlocal local_t2p_l1440_c582685831_12, local_t2p_l1441_1104785d51_13, local_t2p_l1442_929abd217e_28, local_t2p_l1443_15e02f24ea_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l1444_54e75e0d24_60 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_62 = local_t2p_l1444_54e75e0d24_60
                                                                value_63 = local_t2p_l1435_bc94475ec9_0.get()
                                                                if value_63 is None:
                                                                    raise PortableFault(1, None)
                                                                value_64 = value_63.get()
                                                                value_65 = len(value_64.cells)
                                                                value_66 = int(value_65) & ((1 << 64) - 1)
                                                                value_67 = float(value_66)
                                                                value_68 = value_62 < value_67
                                                                value_69 = value_68
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_69:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_70 = local_t2p_l1439_1cd52adf1f_4.get()
                                                                    _stmt_stack[-1].append(value_70)
                                                                    if value_70 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_71 = value_70.get()
                                                                    _stmt_stack[-1].append(value_71)
                                                                    value_72 = local_t2p_l1435_bc94475ec9_0.get()
                                                                    _stmt_stack[-1].append(value_72)
                                                                    if value_72 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_73 = value_72.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = local_t2p_l1444_54e75e0d24_60
                                                                    value_75 = value_74
                                                                    if math.isnan(value_75):
                                                                        value_75 = 0
                                                                    elif math.isinf(value_75):
                                                                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                                                    else:
                                                                        value_75 = int(value_75)
                                                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                                                    if value_76 < 0 or value_76 >= len(value_73.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_77 = value_73.cells[value_76].get()
                                                                    value_78 = value_71.capacity
                                                                    try:
                                                                        value_71.cells.append(_Cell(value_77))
                                                                        value_79 = len(value_71.cells)
                                                                        value_71.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                                                        if value_71.capacity != value_78:
                                                                            value_71.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_80 = local_t2p_l1444_54e75e0d24_60
                                                                    value_81 = value_80 + 1.0
                                                                    local_t2p_l1444_54e75e0d24_60 = value_81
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
                                                    value_82 = local_t2p_l1441_1104785d51_13
                                                    value_83 = value_82 + 1.0
                                                    local_t2p_l1441_1104785d51_13 = value_83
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
                                            value_60()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l1443_15e02f24ea_47
                                        value_85 = value_84 == 96.0
                                        if value_85:
                                            def value_86():
                                                nonlocal local_t2p_l1440_c582685831_12, local_t2p_l1441_1104785d51_13, local_t2p_l1442_929abd217e_28, local_t2p_l1443_15e02f24ea_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l1445_e3624a5e63_86 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_88 = local_t2p_l1445_e3624a5e63_86
                                                                value_89 = local_t2p_l1437_9a268fad33_2.get()
                                                                value_90 = value_88 < value_89
                                                                value_91 = value_90
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_91:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_92 = local_t2p_l1439_1cd52adf1f_4.get()
                                                                    _stmt_stack[-1].append(value_92)
                                                                    if value_92 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_93 = value_92.get()
                                                                    _stmt_stack[-1].append(value_93)
                                                                    value_94 = local_t2p_l1436_130cf73c22_1.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = local_t2p_l1445_e3624a5e63_86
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
                                                                    value_100 = value_93.capacity
                                                                    try:
                                                                        value_93.cells.append(_Cell(value_99))
                                                                        value_101 = len(value_93.cells)
                                                                        value_93.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                        if value_93.capacity != value_100:
                                                                            value_93.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_102 = local_t2p_l1445_e3624a5e63_86
                                                                    value_103 = value_102 + 1.0
                                                                    local_t2p_l1445_e3624a5e63_86 = value_103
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
                                                    value_104 = local_t2p_l1441_1104785d51_13
                                                    value_105 = value_104 + 1.0
                                                    local_t2p_l1441_1104785d51_13 = value_105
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
                                            value_86()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_106 = local_t2p_l1443_15e02f24ea_47
                                        value_107 = value_106 == 39.0
                                        if value_107:
                                            def value_108():
                                                nonlocal local_t2p_l1440_c582685831_12, local_t2p_l1441_1104785d51_13, local_t2p_l1442_929abd217e_28, local_t2p_l1443_15e02f24ea_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        value_109 = local_t2p_l1440_c582685831_12
                                                        local_t2p_l1446_00fdbe6111_109 = value_109
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_111 = local_t2p_l1446_00fdbe6111_109
                                                                value_112 = local_t2p_l1436_130cf73c22_1.get()
                                                                if value_112 is None:
                                                                    raise PortableFault(1, None)
                                                                value_113 = value_112.get()
                                                                value_114 = len(value_113.cells)
                                                                value_115 = int(value_114) & ((1 << 64) - 1)
                                                                value_116 = float(value_115)
                                                                value_117 = value_111 < value_116
                                                                value_118 = value_117
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_118:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_119 = local_t2p_l1439_1cd52adf1f_4.get()
                                                                    _stmt_stack[-1].append(value_119)
                                                                    if value_119 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_120 = value_119.get()
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = local_t2p_l1436_130cf73c22_1.get()
                                                                    _stmt_stack[-1].append(value_121)
                                                                    if value_121 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_122 = value_121.get()
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = local_t2p_l1446_00fdbe6111_109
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
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_129 = local_t2p_l1446_00fdbe6111_109
                                                                    value_130 = value_129 + 1.0
                                                                    local_t2p_l1446_00fdbe6111_109 = value_130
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
                                                    value_131 = local_t2p_l1441_1104785d51_13
                                                    value_132 = value_131 + 1.0
                                                    local_t2p_l1441_1104785d51_13 = value_132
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
                                            value_108()
                                        else:
                                            pass
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l1439_1cd52adf1f_4.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l1442_929abd217e_28
                                value_136 = value_134.capacity
                                try:
                                    value_134.cells.append(_Cell(value_135))
                                    value_137 = len(value_134.cells)
                                    value_134.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                    if value_134.capacity != value_136:
                                        value_134.owner = object()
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
                                value_138 = local_t2p_l1441_1104785d51_13
                                value_139 = value_138 + 1.0
                                local_t2p_l1441_1104785d51_13 = value_139
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748 = False
def fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1):
    "Generated function: fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748"
    global _linked_fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748, unit_3d0c4d3b503e, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748 = True
    with state._heap.frame(state, (local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1549_3e30524fd5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1549_3e30524fd5_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 5:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_wellFormedText_159591____6f8127d136(state, value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        state._heap.poll()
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
                value_14 = local_t2p_l1549_3e30524fd5_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("toWellFormed")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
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

def fn_t2p_rt_core_ts_codePoints_186749____e233a38df0(state, local_t2p_l1556_7a531d00b9_0):
    "Generated function: fn_t2p_rt_core_ts_codePoints_186749____e233a38df0"
    with state._heap.frame(state, (local_t2p_l1556_7a531d00b9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l1557_d39b357e03_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l1557_d39b357e03_2)
                    value_5 = value_4
                local_t2p_l1558_54aa10e485_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1558_54aa10e485_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1559_4bd30f882e_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l1559_4bd30f882e_6
                            value_9 = local_t2p_l1556_7a531d00b9_0.get()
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
                            try:
                                value_16 = local_t2p_l1556_7a531d00b9_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                value_18 = local_t2p_l1559_4bd30f882e_6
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
                                local_t2p_l1560_43509ccb20_21 = value_21
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1560_43509ccb20_21
                                value_24 = value_23 >= 55296.0
                                value_25 = value_24
                                if value_24:
                                    value_26 = local_t2p_l1560_43509ccb20_21
                                    value_27 = value_26 <= 56319.0
                                    value_25 = value_27
                                value_28 = value_25
                                if value_25:
                                    value_29 = local_t2p_l1559_4bd30f882e_6
                                    value_30 = value_29 + 1.0
                                    value_31 = local_t2p_l1556_7a531d00b9_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = len(value_32.cells)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    value_35 = float(value_34)
                                    value_36 = value_30 < value_35
                                    value_28 = value_36
                                value_37 = value_28
                                if value_28:
                                    value_38 = local_t2p_l1556_7a531d00b9_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l1559_4bd30f882e_6
                                    value_41 = value_40 + 1.0
                                    value_42 = value_41
                                    if math.isnan(value_42):
                                        value_42 = 0
                                    elif math.isinf(value_42):
                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                    else:
                                        value_42 = int(value_42)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    if value_43 < 0 or value_43 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_44 = value_39.cells[value_43].get()
                                    value_45 = value_44 >= 56320.0
                                    value_37 = value_45
                                value_46 = value_37
                                if value_37:
                                    value_47 = local_t2p_l1556_7a531d00b9_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1559_4bd30f882e_6
                                    value_50 = value_49 + 1.0
                                    value_51 = value_50
                                    if math.isnan(value_51):
                                        value_51 = 0
                                    elif math.isinf(value_51):
                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                    else:
                                        value_51 = int(value_51)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    if value_52 < 0 or value_52 >= len(value_48.cells):
                                        raise PortableFault(1, None)
                                    value_53 = value_48.cells[value_52].get()
                                    value_54 = value_53 <= 57343.0
                                    value_46 = value_54
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l1558_54aa10e485_5
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l1560_43509ccb20_21
                                        value_58 = value_57 - 55296.0
                                        value_59 = value_58 * 1024.0
                                        value_60 = local_t2p_l1556_7a531d00b9_0.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l1559_4bd30f882e_6
                                        value_63 = value_62 + 1.0
                                        value_64 = value_63
                                        if math.isnan(value_64):
                                            value_64 = 0
                                        elif math.isinf(value_64):
                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                        else:
                                            value_64 = int(value_64)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        if value_65 < 0 or value_65 >= len(value_61.cells):
                                            raise PortableFault(1, None)
                                        value_66 = value_61.cells[value_65].get()
                                        value_67 = value_66 - 56320.0
                                        value_68 = value_59 + value_67
                                        value_69 = value_68 + 65536.0
                                        value_70 = value_56.capacity
                                        try:
                                            value_56.cells.append(_Cell(value_69))
                                            value_71 = len(value_56.cells)
                                            value_56.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                            if value_56.capacity != value_70:
                                                value_56.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_72 = local_t2p_l1559_4bd30f882e_6
                                        value_73 = value_72 + 1.0
                                        local_t2p_l1559_4bd30f882e_6 = value_73
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l1558_54aa10e485_5
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l1560_43509ccb20_21
                                        value_77 = value_75.capacity
                                        try:
                                            value_75.cells.append(_Cell(value_76))
                                            value_78 = len(value_75.cells)
                                            value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                            if value_75.capacity != value_77:
                                                value_75.owner = object()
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
                                value_79 = local_t2p_l1559_4bd30f882e_6
                                value_80 = value_79 + 1.0
                                local_t2p_l1559_4bd30f882e_6 = value_80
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
                value_81 = local_t2p_l1558_54aa10e485_5
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82 = False
def fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, local_t2p_l1643_d4ad2a95d2_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82"
    global _linked_fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82, unit_232313f05355, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82 = True
    with state._heap.frame(state, (local_t2p_l1643_d4ad2a95d2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1643_d4ad2a95d2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_3)
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1643_d4ad2a95d2_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                        value_9 = value_8 + " is not a function"
                        value_10 = "" + value_9
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29 = False
def fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29(state, local_t2p_l1832_71b22adde8_0, local_t2p_l1833_9d67f16946_1):
    "Generated function: fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29"
    global _linked_fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29 = True
    with state._heap.frame(state, (local_t2p_l1832_71b22adde8_0, local_t2p_l1833_9d67f16946_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1832_71b22adde8_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l1834_3aa752bfd6_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l1834_3aa752bfd6_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1835_90b486be38_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1835_90b486be38_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_20)
                local_t2p_l1836_728bf8f32b_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1836_728bf8f32b_21
                value_24 = value_23 < 0.0
                if value_24:
                    try:
                        local_t2p_l1836_728bf8f32b_21 = 0.0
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
                value_25 = local_t2p_l1836_728bf8f32b_21
                value_26 = value_25 > 9007199254740991.0
                if value_26:
                    try:
                        local_t2p_l1836_728bf8f32b_21 = 9007199254740991.0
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
                value_27 = local_t2p_l1833_9d67f16946_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1836_728bf8f32b_21
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_31, value_33, value_34)
                local_t2p_l1837_6226aaa3da_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1833_9d67f16946_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1836_728bf8f32b_21
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1836_728bf8f32b_21
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_41, value_43, value_45)
                local_t2p_l1838_93c4bf17fb_46 = value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l1835_90b486be38_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l1838_93c4bf17fb_46
                value_51 = local_t2p_l1837_6226aaa3da_35
                value_52 = value_50 > value_51
                if value_52:
                    value_54 = local_t2p_l1838_93c4bf17fb_46
                    value_55 = local_t2p_l1837_6226aaa3da_35
                    value_56 = value_54 - value_55
                    value_53 = value_56
                else:
                    value_53 = 0.0
                value_57 = _Cell(value_53)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_49, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l1839_d5e07013e0_58 = _roots.bind(_Cell(value_58))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1840_519ddbc968_59 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_61 = local_t2p_l1837_6226aaa3da_35
                    local_t2p_l1841_37671b7c6f_61 = value_61
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_63 = local_t2p_l1841_37671b7c6f_61
                            value_64 = local_t2p_l1838_93c4bf17fb_46
                            value_65 = value_63 < value_64
                            value_66 = value_65
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_66:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_67 = local_t2p_l1841_37671b7c6f_61
                                            local_t2p_l1842_ea6b8f385e_67 = value_67
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_69 = local_t2p_l1842_ea6b8f385e_67
                                        value_70 = value_69 == 0.0
                                        if value_70:
                                            value_71 = "0"
                                        else:
                                            value_72 = local_t2p_l1842_ea6b8f385e_67
                                            value_73 = _roots.keep(_t2p_float_text(value_72, 64, "Decimal"))
                                            value_71 = value_73
                                        value_74 = _roots.keep(value_71)
                                    value_75 = "" + value_74
                                    value_76 = value_75
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                    _stmt_stack[-1].append(value_77)
                                    state._heap.poll()
                                    local_t2p_l1843_a2928fea3d_77 = _roots.bind(_Cell(value_77))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_79 = local_t2p_l1835_90b486be38_14.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l1843_a2928fea3d_77.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_80, value_82)
                                    if value_83:
                                        def value_84():
                                            nonlocal local_t2p_l1836_728bf8f32b_21, local_t2p_l1837_6226aaa3da_35, local_t2p_l1838_93c4bf17fb_46, local_t2p_l1840_519ddbc968_59, local_t2p_l1841_37671b7c6f_61
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l1839_d5e07013e0_58.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_87 = local_t2p_l1840_519ddbc968_59
                                                        local_t2p_l1844_94b0f3c920_87 = value_87
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_89 = local_t2p_l1844_94b0f3c920_87
                                                    value_90 = value_89 == 0.0
                                                    if value_90:
                                                        value_91 = "0"
                                                    else:
                                                        value_92 = local_t2p_l1844_94b0f3c920_87
                                                        value_93 = _roots.keep(_t2p_float_text(value_92, 64, "Decimal"))
                                                        value_91 = value_93
                                                    value_94 = _roots.keep(value_91)
                                                value_95 = "" + value_94
                                                value_96 = value_95
                                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                                _stmt_stack[-1].append(value_97)
                                                state._heap.poll()
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = local_t2p_l1835_90b486be38_14.get()
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l1843_a2928fea3d_77.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_86, value_98, value_104)
                                        value_84()
                                    else:
                                        def value_106():
                                            nonlocal local_t2p_l1836_728bf8f32b_21, local_t2p_l1837_6226aaa3da_35, local_t2p_l1838_93c4bf17fb_46, local_t2p_l1840_519ddbc968_59, local_t2p_l1841_37671b7c6f_61
                                            _stmt_stack.append([])
                                            try:
                                                value_107 = local_t2p_l1839_d5e07013e0_58.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3(state, value_108)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
                                try:
                                    value_110 = local_t2p_l1840_519ddbc968_59
                                    value_111 = value_110 + 1.0
                                    local_t2p_l1840_519ddbc968_59 = value_111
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
                                value_112 = local_t2p_l1841_37671b7c6f_61
                                value_113 = value_112 + 1.0
                                local_t2p_l1841_37671b7c6f_61 = value_113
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
                value_114 = local_t2p_l1839_d5e07013e0_58.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("length")
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l1840_519ddbc968_59
                value_118 = value_117
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                _stmt_stack[-1].append(value_119)
                state._heap.poll()
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_115, value_116, value_120)
            except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l1839_d5e07013e0_58.get()
                _roots.operands[0].append(value_122)
                return value_122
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

_linked_fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74 = False
def fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74(state, local_t2p_l1985_5cf8a280ac_0, local_t2p_l1986_f10bbc911d_1, local_t2p_l1987_b6d538e9cc_2, local_t2p_l1988_484bf9175f_3, local_t2p_l1989_b097d7e915_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74"
    global _linked_fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74 = True
    with state._heap.frame(state, (local_t2p_l1985_5cf8a280ac_0, local_t2p_l1986_f10bbc911d_1, local_t2p_l1987_b6d538e9cc_2, local_t2p_l1988_484bf9175f_3, local_t2p_l1989_b097d7e915_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l1985_5cf8a280ac_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l1990_3d7817d003_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l1987_b6d538e9cc_2.get()
                local_t2p_l1991_c8a5228dd7_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l1989_b097d7e915_4.get()
                local_t2p_l1992_067d0656f1_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1990_3d7817d003_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1986_f10bbc911d_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1991_c8a5228dd7_10
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_sortSlice_216162____dd87319ed0(state, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1993_5c4acc44af_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l1986_f10bbc911d_1.get()
                local_t2p_l1994_71b75ba5a0_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1995_68253e7ea1_23 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l1988_484bf9175f_3.get()
                local_t2p_l1996_356c446084_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = None
                try:
                    value_29 = local_t2p_l1990_3d7817d003_8.get()
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = local_t2p_l1994_71b75ba5a0_22
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = local_t2p_l1990_3d7817d003_8.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = local_t2p_l1996_356c446084_25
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
                if value_27 is not None:
                    raise value_27
                if value_34 < 0 or value_34 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_28.cells[value_34].value = value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l1994_71b75ba5a0_22
                value_42 = value_41 + 1.0
                local_t2p_l1994_71b75ba5a0_22 = value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = local_t2p_l1996_356c446084_25
                value_44 = value_43 + 1.0
                local_t2p_l1996_356c446084_25 = value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = local_t2p_l1992_067d0656f1_12
                value_46 = value_45 - 1.0
                local_t2p_l1992_067d0656f1_12 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1997_acde40acd6_46 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l1992_067d0656f1_12
                value_49 = value_48 == 0.0
                if value_49:
                    try:
                        local_t2p_l1997_acde40acd6_46 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l1991_c8a5228dd7_10
                        value_51 = value_50 == 1.0
                        if value_51:
                            try:
                                local_t2p_l1997_acde40acd6_46 = 2.0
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l1985_5cf8a280ac_0.get()
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                value_54 = (value_53._fields[7].get() if value_53._addressed & (1 << 7) else value_53._fields[7])
                local_t2p_l1998_b44d98d499_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_56 = local_t2p_l1997_acde40acd6_46
                        value_57 = value_56 == 0.0
                        value_58 = value_57
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_58:
                        break
                    try:
                        try:
                            local_t2p_l1999_8519d420e3_58 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2000_20f210833c_59 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_61 = local_t2p_l1997_acde40acd6_46
                                    value_62 = value_61 == 0.0
                                    value_63 = value_62
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_63:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_64 = local_t2p_l1985_5cf8a280ac_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l1990_3d7817d003_8.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l1996_356c446084_25
                                        value_69 = value_68
                                        if math.isnan(value_69):
                                            value_69 = 0
                                        elif math.isinf(value_69):
                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                        else:
                                            value_69 = int(value_69)
                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                        if value_70 < 0 or value_70 >= len(value_67.cells):
                                            raise PortableFault(1, None)
                                        value_71 = value_67.cells[value_70].get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l1993_5c4acc44af_20.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l1995_68253e7ea1_23
                                        value_76 = value_75
                                        if math.isnan(value_76):
                                            value_76 = 0
                                        elif math.isinf(value_76):
                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                        else:
                                            value_76 = int(value_76)
                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                        if value_77 < 0 or value_77 >= len(value_74.cells):
                                            raise PortableFault(1, None)
                                        value_78 = value_74.cells[value_77].get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_65, value_72, value_79)
                                        value_81 = value_80 < 0.0
                                        if value_81:
                                            def value_82():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59
                                                try:
                                                    value_83 = None
                                                    try:
                                                        value_85 = local_t2p_l1990_3d7817d003_8.get()
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        value_84 = value_86
                                                    except PortableFault as value_87:
                                                        value_83 = value_87
                                                        value_84 = None
                                                    value_88 = local_t2p_l1994_71b75ba5a0_22
                                                    value_89 = value_88
                                                    if math.isnan(value_89):
                                                        value_89 = 0
                                                    elif math.isinf(value_89):
                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                    else:
                                                        value_89 = int(value_89)
                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                    value_91 = local_t2p_l1990_3d7817d003_8.get()
                                                    if value_91 is None:
                                                        raise PortableFault(1, None)
                                                    value_92 = value_91.get()
                                                    value_93 = local_t2p_l1996_356c446084_25
                                                    value_94 = value_93
                                                    if math.isnan(value_94):
                                                        value_94 = 0
                                                    elif math.isinf(value_94):
                                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                    else:
                                                        value_94 = int(value_94)
                                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                                    if value_95 < 0 or value_95 >= len(value_92.cells):
                                                        raise PortableFault(1, None)
                                                    value_96 = value_92.cells[value_95].get()
                                                    if value_83 is not None:
                                                        raise value_83
                                                    if value_90 < 0 or value_90 >= len(value_84.cells):
                                                        raise PortableFault(1, None)
                                                    value_84.cells[value_90].value = value_96
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_97 = local_t2p_l1994_71b75ba5a0_22
                                                    value_98 = value_97 + 1.0
                                                    local_t2p_l1994_71b75ba5a0_22 = value_98
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_99 = local_t2p_l1996_356c446084_25
                                                    value_100 = value_99 + 1.0
                                                    local_t2p_l1996_356c446084_25 = value_100
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_101 = local_t2p_l2000_20f210833c_59
                                                    value_102 = value_101 + 1.0
                                                    local_t2p_l2000_20f210833c_59 = value_102
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_103 = local_t2p_l1992_067d0656f1_12
                                                    value_104 = value_103 - 1.0
                                                    local_t2p_l1992_067d0656f1_12 = value_104
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l1999_8519d420e3_58 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l1992_067d0656f1_12
                                                    value_106 = value_105 == 0.0
                                                    if value_106:
                                                        try:
                                                            local_t2p_l1997_acde40acd6_46 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_107 = local_t2p_l2000_20f210833c_59
                                                            value_108 = local_t2p_l1998_b44d98d499_54
                                                            value_109 = value_107 >= value_108
                                                            if value_109:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_82()
                                        else:
                                            def value_110():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59
                                                try:
                                                    value_111 = None
                                                    try:
                                                        value_113 = local_t2p_l1990_3d7817d003_8.get()
                                                        if value_113 is None:
                                                            raise PortableFault(1, None)
                                                        value_114 = value_113.get()
                                                        value_112 = value_114
                                                    except PortableFault as value_115:
                                                        value_111 = value_115
                                                        value_112 = None
                                                    value_116 = local_t2p_l1994_71b75ba5a0_22
                                                    value_117 = value_116
                                                    if math.isnan(value_117):
                                                        value_117 = 0
                                                    elif math.isinf(value_117):
                                                        value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                                    else:
                                                        value_117 = int(value_117)
                                                    value_118 = int(value_117) & ((1 << 64) - 1)
                                                    value_119 = local_t2p_l1993_5c4acc44af_20.get()
                                                    if value_119 is None:
                                                        raise PortableFault(1, None)
                                                    value_120 = value_119.get()
                                                    value_121 = local_t2p_l1995_68253e7ea1_23
                                                    value_122 = value_121
                                                    if math.isnan(value_122):
                                                        value_122 = 0
                                                    elif math.isinf(value_122):
                                                        value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                                    else:
                                                        value_122 = int(value_122)
                                                    value_123 = int(value_122) & ((1 << 64) - 1)
                                                    if value_123 < 0 or value_123 >= len(value_120.cells):
                                                        raise PortableFault(1, None)
                                                    value_124 = value_120.cells[value_123].get()
                                                    if value_111 is not None:
                                                        raise value_111
                                                    if value_118 < 0 or value_118 >= len(value_112.cells):
                                                        raise PortableFault(1, None)
                                                    value_112.cells[value_118].value = value_124
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_125 = local_t2p_l1994_71b75ba5a0_22
                                                    value_126 = value_125 + 1.0
                                                    local_t2p_l1994_71b75ba5a0_22 = value_126
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_127 = local_t2p_l1995_68253e7ea1_23
                                                    value_128 = value_127 + 1.0
                                                    local_t2p_l1995_68253e7ea1_23 = value_128
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_129 = local_t2p_l1999_8519d420e3_58
                                                    value_130 = value_129 + 1.0
                                                    local_t2p_l1999_8519d420e3_58 = value_130
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_131 = local_t2p_l1991_c8a5228dd7_10
                                                    value_132 = value_131 - 1.0
                                                    local_t2p_l1991_c8a5228dd7_10 = value_132
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2000_20f210833c_59 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_133 = local_t2p_l1991_c8a5228dd7_10
                                                    value_134 = value_133 == 1.0
                                                    if value_134:
                                                        try:
                                                            local_t2p_l1997_acde40acd6_46 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_135 = local_t2p_l1999_8519d420e3_58
                                                            value_136 = local_t2p_l1998_b44d98d499_54
                                                            value_137 = value_135 >= value_136
                                                            if value_137:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_110()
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
                            value_138 = local_t2p_l1997_acde40acd6_46
                            value_139 = value_138 != 0.0
                            if value_139:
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
                            value_140 = local_t2p_l1998_b44d98d499_54
                            value_141 = value_140 + 1.0
                            local_t2p_l1998_b44d98d499_54 = value_141
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2001_7ef093e21e_141 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_143 = local_t2p_l1997_acde40acd6_46
                                    value_144 = value_143 == 0.0
                                    value_145 = value_144
                                    if value_144:
                                        value_146 = local_t2p_l2001_7ef093e21e_141
                                        value_147 = value_146
                                        if not value_146:
                                            value_148 = local_t2p_l1999_8519d420e3_58
                                            value_149 = state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.get()
                                            value_150 = value_148 >= value_149
                                            value_147 = value_150
                                        value_151 = value_147
                                        if not value_147:
                                            value_152 = local_t2p_l2000_20f210833c_59
                                            value_153 = state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.get()
                                            value_154 = value_152 >= value_153
                                            value_151 = value_154
                                        value_145 = value_151
                                    value_155 = value_145
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_155:
                                    break
                                try:
                                    try:
                                        local_t2p_l2001_7ef093e21e_141 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_156 = local_t2p_l1998_b44d98d499_54
                                        value_157 = value_156 - 1.0
                                        local_t2p_l1998_b44d98d499_54 = value_157
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_158 = local_t2p_l1998_b44d98d499_54
                                        value_159 = value_158 < 1.0
                                        if value_159:
                                            def value_160():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59, local_t2p_l2001_7ef093e21e_141
                                                try:
                                                    local_t2p_l1998_b44d98d499_54 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_160()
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
                                        value_161 = None
                                        try:
                                            value_163 = local_t2p_l1985_5cf8a280ac_0.get()
                                            if value_163 is None:
                                                raise PortableFault(1, None)
                                            value_164 = value_163.get()
                                            value_162 = value_164
                                        except PortableFault as value_165:
                                            value_161 = value_165
                                            value_162 = None
                                        value_166 = local_t2p_l1998_b44d98d499_54
                                        if value_161 is not None:
                                            raise value_161
                                        value_162._cell(7).value = value_166
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_167 = local_t2p_l1985_5cf8a280ac_0.get()
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = local_t2p_l1993_5c4acc44af_20.get()
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = _Cell(value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = local_t2p_l1990_3d7817d003_8.get()
                                        _stmt_stack[-1].append(value_171)
                                        if value_171 is None:
                                            raise PortableFault(1, None)
                                        value_172 = value_171.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l1996_356c446084_25
                                        value_174 = value_173
                                        if math.isnan(value_174):
                                            value_174 = 0
                                        elif math.isinf(value_174):
                                            value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                        else:
                                            value_174 = int(value_174)
                                        value_175 = int(value_174) & ((1 << 64) - 1)
                                        if value_175 < 0 or value_175 >= len(value_172.cells):
                                            raise PortableFault(1, None)
                                        value_176 = value_172.cells[value_175].get()
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = local_t2p_l1995_68253e7ea1_23
                                        value_179 = _Cell(value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = local_t2p_l1991_c8a5228dd7_10
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortGallopRight_217896____7dbbdc9cec(state, value_168, value_170, value_177, value_179, value_181, value_182)
                                        local_t2p_l1999_8519d420e3_58 = value_183
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_184 = local_t2p_l1999_8519d420e3_58
                                        value_185 = value_184 > 0.0
                                        if value_185:
                                            def value_186():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59, local_t2p_l2001_7ef093e21e_141
                                                _stmt_stack.append([])
                                                try:
                                                    value_187 = local_t2p_l1993_5c4acc44af_20.get()
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = _Cell(value_187)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = local_t2p_l1995_68253e7ea1_23
                                                    value_190 = _Cell(value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = local_t2p_l1990_3d7817d003_8.get()
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = local_t2p_l1994_71b75ba5a0_22
                                                    value_194 = _Cell(value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = local_t2p_l1999_8519d420e3_58
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_188, value_190, value_192, value_194, value_196)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_198 = local_t2p_l1994_71b75ba5a0_22
                                                    value_199 = local_t2p_l1999_8519d420e3_58
                                                    value_200 = value_198 + value_199
                                                    local_t2p_l1994_71b75ba5a0_22 = value_200
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_201 = local_t2p_l1995_68253e7ea1_23
                                                    value_202 = local_t2p_l1999_8519d420e3_58
                                                    value_203 = value_201 + value_202
                                                    local_t2p_l1995_68253e7ea1_23 = value_203
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_204 = local_t2p_l1991_c8a5228dd7_10
                                                    value_205 = local_t2p_l1999_8519d420e3_58
                                                    value_206 = value_204 - value_205
                                                    local_t2p_l1991_c8a5228dd7_10 = value_206
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_207 = local_t2p_l1991_c8a5228dd7_10
                                                    value_208 = value_207 == 1.0
                                                    if value_208:
                                                        try:
                                                            local_t2p_l1997_acde40acd6_46 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_209 = local_t2p_l1991_c8a5228dd7_10
                                                    value_210 = value_209 == 0.0
                                                    if value_210:
                                                        try:
                                                            local_t2p_l1997_acde40acd6_46 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_186()
                                        else:
                                            pass
                                    try:
                                        value_211 = None
                                        try:
                                            value_213 = local_t2p_l1990_3d7817d003_8.get()
                                            if value_213 is None:
                                                raise PortableFault(1, None)
                                            value_214 = value_213.get()
                                            value_212 = value_214
                                        except PortableFault as value_215:
                                            value_211 = value_215
                                            value_212 = None
                                        value_216 = local_t2p_l1994_71b75ba5a0_22
                                        value_217 = value_216
                                        if math.isnan(value_217):
                                            value_217 = 0
                                        elif math.isinf(value_217):
                                            value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                                        else:
                                            value_217 = int(value_217)
                                        value_218 = int(value_217) & ((1 << 64) - 1)
                                        value_219 = local_t2p_l1990_3d7817d003_8.get()
                                        if value_219 is None:
                                            raise PortableFault(1, None)
                                        value_220 = value_219.get()
                                        value_221 = local_t2p_l1996_356c446084_25
                                        value_222 = value_221
                                        if math.isnan(value_222):
                                            value_222 = 0
                                        elif math.isinf(value_222):
                                            value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                                        else:
                                            value_222 = int(value_222)
                                        value_223 = int(value_222) & ((1 << 64) - 1)
                                        if value_223 < 0 or value_223 >= len(value_220.cells):
                                            raise PortableFault(1, None)
                                        value_224 = value_220.cells[value_223].get()
                                        if value_211 is not None:
                                            raise value_211
                                        if value_218 < 0 or value_218 >= len(value_212.cells):
                                            raise PortableFault(1, None)
                                        value_212.cells[value_218].value = value_224
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_225 = local_t2p_l1994_71b75ba5a0_22
                                        value_226 = value_225 + 1.0
                                        local_t2p_l1994_71b75ba5a0_22 = value_226
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_227 = local_t2p_l1996_356c446084_25
                                        value_228 = value_227 + 1.0
                                        local_t2p_l1996_356c446084_25 = value_228
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_229 = local_t2p_l1992_067d0656f1_12
                                        value_230 = value_229 - 1.0
                                        local_t2p_l1992_067d0656f1_12 = value_230
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_231 = local_t2p_l1992_067d0656f1_12
                                        value_232 = value_231 == 0.0
                                        if value_232:
                                            def value_233():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59, local_t2p_l2001_7ef093e21e_141
                                                try:
                                                    local_t2p_l1997_acde40acd6_46 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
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
                                            value_233()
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
                                        value_234 = local_t2p_l1985_5cf8a280ac_0.get()
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = _Cell(value_234)
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = local_t2p_l1990_3d7817d003_8.get()
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = _Cell(value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = local_t2p_l1993_5c4acc44af_20.get()
                                        _stmt_stack[-1].append(value_238)
                                        if value_238 is None:
                                            raise PortableFault(1, None)
                                        value_239 = value_238.get()
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = local_t2p_l1995_68253e7ea1_23
                                        value_241 = value_240
                                        if math.isnan(value_241):
                                            value_241 = 0
                                        elif math.isinf(value_241):
                                            value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                        else:
                                            value_241 = int(value_241)
                                        value_242 = int(value_241) & ((1 << 64) - 1)
                                        if value_242 < 0 or value_242 >= len(value_239.cells):
                                            raise PortableFault(1, None)
                                        value_243 = value_239.cells[value_242].get()
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l1996_356c446084_25
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = local_t2p_l1992_067d0656f1_12
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = unit_73e301235121.fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468(state, value_235, value_237, value_244, value_246, value_248, value_249)
                                        local_t2p_l2000_20f210833c_59 = value_250
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_251 = local_t2p_l2000_20f210833c_59
                                        value_252 = value_251 > 0.0
                                        if value_252:
                                            def value_253():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59, local_t2p_l2001_7ef093e21e_141
                                                _stmt_stack.append([])
                                                try:
                                                    value_254 = local_t2p_l1990_3d7817d003_8.get()
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = _Cell(value_254)
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = local_t2p_l1996_356c446084_25
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = local_t2p_l1990_3d7817d003_8.get()
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = local_t2p_l1994_71b75ba5a0_22
                                                    value_261 = _Cell(value_260)
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = local_t2p_l2000_20f210833c_59
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_255, value_257, value_259, value_261, value_263)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_265 = local_t2p_l1994_71b75ba5a0_22
                                                    value_266 = local_t2p_l2000_20f210833c_59
                                                    value_267 = value_265 + value_266
                                                    local_t2p_l1994_71b75ba5a0_22 = value_267
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_268 = local_t2p_l1996_356c446084_25
                                                    value_269 = local_t2p_l2000_20f210833c_59
                                                    value_270 = value_268 + value_269
                                                    local_t2p_l1996_356c446084_25 = value_270
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_271 = local_t2p_l1992_067d0656f1_12
                                                    value_272 = local_t2p_l2000_20f210833c_59
                                                    value_273 = value_271 - value_272
                                                    local_t2p_l1992_067d0656f1_12 = value_273
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_274 = local_t2p_l1992_067d0656f1_12
                                                    value_275 = value_274 == 0.0
                                                    if value_275:
                                                        try:
                                                            local_t2p_l1997_acde40acd6_46 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_253()
                                        else:
                                            pass
                                    try:
                                        value_276 = None
                                        try:
                                            value_278 = local_t2p_l1990_3d7817d003_8.get()
                                            if value_278 is None:
                                                raise PortableFault(1, None)
                                            value_279 = value_278.get()
                                            value_277 = value_279
                                        except PortableFault as value_280:
                                            value_276 = value_280
                                            value_277 = None
                                        value_281 = local_t2p_l1994_71b75ba5a0_22
                                        value_282 = value_281
                                        if math.isnan(value_282):
                                            value_282 = 0
                                        elif math.isinf(value_282):
                                            value_282 = ((1 << 64) - 1) if value_282 > 0 else 0
                                        else:
                                            value_282 = int(value_282)
                                        value_283 = int(value_282) & ((1 << 64) - 1)
                                        value_284 = local_t2p_l1993_5c4acc44af_20.get()
                                        if value_284 is None:
                                            raise PortableFault(1, None)
                                        value_285 = value_284.get()
                                        value_286 = local_t2p_l1995_68253e7ea1_23
                                        value_287 = value_286
                                        if math.isnan(value_287):
                                            value_287 = 0
                                        elif math.isinf(value_287):
                                            value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                                        else:
                                            value_287 = int(value_287)
                                        value_288 = int(value_287) & ((1 << 64) - 1)
                                        if value_288 < 0 or value_288 >= len(value_285.cells):
                                            raise PortableFault(1, None)
                                        value_289 = value_285.cells[value_288].get()
                                        if value_276 is not None:
                                            raise value_276
                                        if value_283 < 0 or value_283 >= len(value_277.cells):
                                            raise PortableFault(1, None)
                                        value_277.cells[value_283].value = value_289
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_290 = local_t2p_l1994_71b75ba5a0_22
                                        value_291 = value_290 + 1.0
                                        local_t2p_l1994_71b75ba5a0_22 = value_291
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_292 = local_t2p_l1995_68253e7ea1_23
                                        value_293 = value_292 + 1.0
                                        local_t2p_l1995_68253e7ea1_23 = value_293
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_294 = local_t2p_l1991_c8a5228dd7_10
                                        value_295 = value_294 - 1.0
                                        local_t2p_l1991_c8a5228dd7_10 = value_295
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_296 = local_t2p_l1991_c8a5228dd7_10
                                        value_297 = value_296 == 1.0
                                        if value_297:
                                            def value_298():
                                                nonlocal local_t2p_l1991_c8a5228dd7_10, local_t2p_l1992_067d0656f1_12, local_t2p_l1994_71b75ba5a0_22, local_t2p_l1995_68253e7ea1_23, local_t2p_l1996_356c446084_25, local_t2p_l1997_acde40acd6_46, local_t2p_l1998_b44d98d499_54, local_t2p_l1999_8519d420e3_58, local_t2p_l2000_20f210833c_59, local_t2p_l2001_7ef093e21e_141
                                                try:
                                                    local_t2p_l1997_acde40acd6_46 = 2.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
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
                                            value_298()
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
                        _stmt_stack.append([])
                        try:
                            value_299 = local_t2p_l1997_acde40acd6_46
                            value_300 = value_299 != 0.0
                            if value_300:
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
                            value_301 = local_t2p_l1998_b44d98d499_54
                            value_302 = value_301 + 1.0
                            local_t2p_l1998_b44d98d499_54 = value_302
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_303 = None
                            try:
                                value_305 = local_t2p_l1985_5cf8a280ac_0.get()
                                if value_305 is None:
                                    raise PortableFault(1, None)
                                value_306 = value_305.get()
                                value_304 = value_306
                            except PortableFault as value_307:
                                value_303 = value_307
                                value_304 = None
                            value_308 = local_t2p_l1998_b44d98d499_54
                            if value_303 is not None:
                                raise value_303
                            value_304._cell(7).value = value_308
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
                value_309 = local_t2p_l1997_acde40acd6_46
                value_310 = value_309 == 1.0
                if value_310:
                    _stmt_stack.append([])
                    try:
                        value_311 = local_t2p_l1991_c8a5228dd7_10
                        value_312 = value_311 > 0.0
                        if value_312:
                            _stmt_stack.append([])
                            try:
                                value_313 = local_t2p_l1993_5c4acc44af_20.get()
                                _stmt_stack[-1].append(value_313)
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = local_t2p_l1995_68253e7ea1_23
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = local_t2p_l1990_3d7817d003_8.get()
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = local_t2p_l1994_71b75ba5a0_22
                                value_320 = _Cell(value_319)
                                _stmt_stack[-1].append(value_320)
                                value_321 = local_t2p_l1991_c8a5228dd7_10
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_314, value_316, value_318, value_320, value_322)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_324 = local_t2p_l1990_3d7817d003_8.get()
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l1996_356c446084_25
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = local_t2p_l1990_3d7817d003_8.get()
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = local_t2p_l1994_71b75ba5a0_22
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = local_t2p_l1992_067d0656f1_12
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_325, value_327, value_329, value_331, value_333)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_335 = None
                        try:
                            value_337 = local_t2p_l1990_3d7817d003_8.get()
                            if value_337 is None:
                                raise PortableFault(1, None)
                            value_338 = value_337.get()
                            value_336 = value_338
                        except PortableFault as value_339:
                            value_335 = value_339
                            value_336 = None
                        value_340 = local_t2p_l1994_71b75ba5a0_22
                        value_341 = local_t2p_l1992_067d0656f1_12
                        value_342 = value_340 + value_341
                        value_343 = value_342
                        if math.isnan(value_343):
                            value_343 = 0
                        elif math.isinf(value_343):
                            value_343 = ((1 << 64) - 1) if value_343 > 0 else 0
                        else:
                            value_343 = int(value_343)
                        value_344 = int(value_343) & ((1 << 64) - 1)
                        value_345 = local_t2p_l1993_5c4acc44af_20.get()
                        if value_345 is None:
                            raise PortableFault(1, None)
                        value_346 = value_345.get()
                        value_347 = local_t2p_l1995_68253e7ea1_23
                        value_348 = value_347
                        if math.isnan(value_348):
                            value_348 = 0
                        elif math.isinf(value_348):
                            value_348 = ((1 << 64) - 1) if value_348 > 0 else 0
                        else:
                            value_348 = int(value_348)
                        value_349 = int(value_348) & ((1 << 64) - 1)
                        if value_349 < 0 or value_349 >= len(value_346.cells):
                            raise PortableFault(1, None)
                        value_350 = value_346.cells[value_349].get()
                        if value_335 is not None:
                            raise value_335
                        if value_344 < 0 or value_344 >= len(value_336.cells):
                            raise PortableFault(1, None)
                        value_336.cells[value_344].value = value_350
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad = False
def fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad(state, local_t2p_l2150_67249b4711_0):
    "Generated function: fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad"
    global _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad = True
    with state._heap.frame(state, (local_t2p_l2150_67249b4711_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2150_67249b4711_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2150_67249b4711_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_6)
                        value_8 = "Property description must be an object: " + value_7
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l2151_c22b369a8e_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2151_c22b369a8e_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_19 = [_Cell(item) for item in ("enumerable", "configurable", "value", "writable", "get", "set",)]
                        value_20 = _Vector(value_19, 6)
                        local_t2p_l2152_c7ee8a98fe_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l2152_c7ee8a98fe_20)
                    value_23 = value_22
                local_t2p_l2153_4c8d611b52_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2153_4c8d611b52_23)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2154_e34bf3a406_24 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2155_4d58ccb075_25 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2156_3417de69d5_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l2156_3417de69d5_26
                            value_29 = local_t2p_l2153_4c8d611b52_23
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
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l2153_4c8d611b52_23
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = local_t2p_l2156_3417de69d5_26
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
                                    local_t2p_l2157_93a8b1c3f5_41 = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l2150_67249b4711_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l2157_93a8b1c3f5_41
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_44, value_46)
                                    value_48 = not (value_47)
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l2154_e34bf3a406_24, local_t2p_l2155_4d58ccb075_25, local_t2p_l2156_3417de69d5_26, local_t2p_l2157_93a8b1c3f5_41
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
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2150_67249b4711_0.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l2157_93a8b1c3f5_41
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l2158_8e8c6bef3e_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_56 = local_t2p_l2157_93a8b1c3f5_41
                                    value_57 = value_56 == "get"
                                    value_58 = value_57
                                    if not value_57:
                                        value_59 = local_t2p_l2157_93a8b1c3f5_41
                                        value_60 = value_59 == "set"
                                        value_58 = value_60
                                    if value_58:
                                        def value_61():
                                            nonlocal local_t2p_l2154_e34bf3a406_24, local_t2p_l2155_4d58ccb075_25, local_t2p_l2156_3417de69d5_26, local_t2p_l2157_93a8b1c3f5_41
                                            with _roots.heap.statement_context:
                                                value_62 = local_t2p_l2158_8e8c6bef3e_54.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = value_62.tag
                                                value_64 = value_63 != 0
                                                value_65 = value_64
                                                if value_64:
                                                    value_66 = local_t2p_l2158_8e8c6bef3e_54.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_67)
                                                    value_69 = not (value_68)
                                                    value_65 = value_69
                                                if value_65:
                                                    with _roots.heap.statement_context:
                                                        value_70 = local_t2p_l2157_93a8b1c3f5_41
                                                        value_71 = value_70 == "get"
                                                        if value_71:
                                                            value_72 = "Getter must be a function"
                                                        else:
                                                            value_72 = "Setter must be a function"
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        _roots.operands[0].append(value_74)
                                                        return (value_74,)
                                                else:
                                                    pass
                                            try:
                                                local_t2p_l2155_4d58ccb075_25 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_61()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_75():
                                            nonlocal local_t2p_l2154_e34bf3a406_24, local_t2p_l2155_4d58ccb075_25, local_t2p_l2156_3417de69d5_26, local_t2p_l2157_93a8b1c3f5_41
                                            with _roots.heap.statement_context:
                                                value_76 = local_t2p_l2157_93a8b1c3f5_41
                                                value_77 = value_76 == "value"
                                                value_78 = value_77
                                                if not value_77:
                                                    value_79 = local_t2p_l2157_93a8b1c3f5_41
                                                    value_80 = value_79 == "writable"
                                                    value_78 = value_80
                                                if value_78:
                                                    try:
                                                        local_t2p_l2154_e34bf3a406_24 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_75()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l2157_93a8b1c3f5_41
                                    value_82 = value_81 == "enumerable"
                                    value_83 = value_82
                                    if not value_82:
                                        value_84 = local_t2p_l2157_93a8b1c3f5_41
                                        value_85 = value_84 == "configurable"
                                        value_83 = value_85
                                    value_86 = value_83
                                    if not value_83:
                                        value_87 = local_t2p_l2157_93a8b1c3f5_41
                                        value_88 = value_87 == "writable"
                                        value_86 = value_88
                                    if value_86:
                                        def value_89():
                                            nonlocal local_t2p_l2154_e34bf3a406_24, local_t2p_l2155_4d58ccb075_25, local_t2p_l2156_3417de69d5_26, local_t2p_l2157_93a8b1c3f5_41
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = local_t2p_l2158_8e8c6bef3e_54.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                                                value_93 = value_92
                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                                _stmt_stack[-1].append(value_94)
                                                state._heap.poll()
                                                local_t2p_l2158_8e8c6bef3e_54.value = value_94
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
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
                                    value_95 = local_t2p_l2151_c22b369a8e_17
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l2157_93a8b1c3f5_41
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l2158_8e8c6bef3e_54.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_98, value_100)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_102 = local_t2p_l2156_3417de69d5_26
                                value_103 = value_102 + 1.0
                                local_t2p_l2156_3417de69d5_26 = value_103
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
                value_104 = local_t2p_l2154_e34bf3a406_24
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l2155_4d58ccb075_25
                    value_105 = value_106
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_107 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l2151_c22b369a8e_17
                _roots.operands[0].append(value_109)
                return value_109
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

_linked_fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7 = False
def fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7(state, local_t2p_l2169_c902aa9eac_0, local_t2p_l2170_7df8a7419c_1, local_t2p_l2171_ce8cce2c40_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7"
    global _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7 = True
    with state._heap.frame(state, (local_t2p_l2169_c902aa9eac_0, local_t2p_l2170_7df8a7419c_1, local_t2p_l2171_ce8cce2c40_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2169_c902aa9eac_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l2171_ce8cce2c40_2.get()
                        return value_7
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
                value_8 = local_t2p_l2169_c902aa9eac_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("configurable")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                if value_13:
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
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2170_7df8a7419c_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("configurable")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_15, value_16)
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l2170_7df8a7419c_1.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell("configurable")
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                    value_18 = value_24
                if value_18:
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
                value_25 = local_t2p_l2170_7df8a7419c_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("enumerable")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_26, value_27)
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l2170_7df8a7419c_1.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                    value_36 = local_t2p_l2169_c902aa9eac_0.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                    value_42 = value_35 != value_41
                    value_29 = value_42
                if value_29:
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
                value_43 = local_t2p_l2169_c902aa9eac_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("get")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_44, value_45)
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l2169_c902aa9eac_0.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell("set")
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_49, value_50)
                    value_47 = value_51
                local_t2p_l2172_eb77ed1e84_51 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2170_7df8a7419c_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("get")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_54, value_55)
                value_57 = value_56
                if not value_56:
                    value_58 = local_t2p_l2170_7df8a7419c_1.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell("set")
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_59, value_60)
                    value_57 = value_61
                local_t2p_l2173_c718be7f16_61 = value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l2170_7df8a7419c_1.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("value")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_64, value_65)
                value_67 = value_66
                if not value_66:
                    value_68 = local_t2p_l2170_7df8a7419c_1.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell("writable")
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_69, value_70)
                    value_67 = value_71
                local_t2p_l2174_e12d54565e_71 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l2173_c718be7f16_61
                value_74 = value_73
                if not value_73:
                    value_75 = local_t2p_l2174_e12d54565e_71
                    value_74 = value_75
                value_76 = value_74
                if value_74:
                    value_77 = local_t2p_l2173_c718be7f16_61
                    value_78 = local_t2p_l2172_eb77ed1e84_51
                    value_79 = value_77 != value_78
                    value_76 = value_79
                if value_76:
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
                value_80 = local_t2p_l2172_eb77ed1e84_51
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l2170_7df8a7419c_1.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("get")
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_82, value_83)
                        value_85 = value_84
                        if value_84:
                            value_86 = local_t2p_l2170_7df8a7419c_1.get()
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("get")
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l2169_c902aa9eac_0.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell("get")
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_90, value_95)
                            value_97 = not (value_96)
                            value_85 = value_97
                        if value_85:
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
                        value_98 = local_t2p_l2170_7df8a7419c_1.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("set")
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_99, value_100)
                        value_102 = value_101
                        if value_101:
                            value_103 = local_t2p_l2170_7df8a7419c_1.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("set")
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l2169_c902aa9eac_0.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell("set")
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_107, value_112)
                            value_114 = not (value_113)
                            value_102 = value_114
                        if value_102:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l2169_c902aa9eac_0.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("writable")
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                        value_121 = not (value_120)
                        if value_121:
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l2170_7df8a7419c_1.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell("writable")
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_123, value_124)
                                value_126 = value_125
                                if value_125:
                                    value_127 = local_t2p_l2170_7df8a7419c_1.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("writable")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                                    value_126 = value_132
                                if value_126:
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
                                value_133 = local_t2p_l2170_7df8a7419c_1.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("value")
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_134, value_135)
                                value_137 = value_136
                                if value_136:
                                    value_138 = local_t2p_l2170_7df8a7419c_1.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("value")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = local_t2p_l2169_c902aa9eac_0.get()
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("value")
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_142, value_147)
                                    value_149 = not (value_148)
                                    value_137 = value_149
                                if value_137:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595 = False
def fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595(state, local_t2p_l2395_24c24955ca_0, local_t2p_l2396_f7888f7815_1):
    "Generated function: fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595"
    global _linked_fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595 = True
    with state._heap.frame(state, (local_t2p_l2395_24c24955ca_0, local_t2p_l2396_f7888f7815_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2396_f7888f7815_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_createProxy_261669____eaa302862b(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2397_41e4c50039_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2397_41e4c50039_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = local_t2p_l2397_41e4c50039_5
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_262223____79ba2195c5(value_7)
                        local_t2p_l2398_8fbc045fe4_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l2398_8fbc045fe4_8)
                    value_11 = value_10
                local_t2p_l2399_59d403042f_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2399_59d403042f_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2399_59d403042f_11
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1, argument2):
                        return unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_262434____4d119d2472), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_13, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2400_f66aabf3ee_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2400_f66aabf3ee_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2401_867febf691_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2401_867febf691_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2401_867febf691_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("proxy")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2397_41e4c50039_5
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_27, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2401_867febf691_24
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("revoke")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l2400_f66aabf3ee_22
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_33, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l2401_867febf691_24
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed = False
def fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13 = False
def fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("map")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271379____8020889094 = False
def fn_t2p_rt_core_ts_t2p_top_271379____8020889094(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271379____8020889094"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271379____8020889094, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271379____8020889094:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271379____8020889094 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("filter")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = False
def fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665 = False
def fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("slice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29, invoke, clone, state._function_code(fn_t2p_rt_core_ts_arraySlice_206319____e9643e6e29), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104 = False
def fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_errorToString_113678____676516945f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorToString_113678____676516945f, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorToString_113678____676516945f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9(state, local_t2p_l2530_56ff12cf1a_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2530_56ff12cf1a_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = not (value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2530_56ff12cf1a_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772 = False
def fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, local_t2p_l2537_b88b4154ab_0, local_t2p_l2538_280bc3d4f9_1, local_t2p_l2539_daa7cef0fa_2):
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772"
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772, unit_232313f05355, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772 = True
    with state._heap.frame(state, (local_t2p_l2537_b88b4154ab_0, local_t2p_l2538_280bc3d4f9_1, local_t2p_l2539_daa7cef0fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2537_b88b4154ab_0.get()
                value_5 = value_4 + ".prototype."
                value_6 = "Method " + value_5
                value_7 = local_t2p_l2538_280bc3d4f9_1.get()
                value_8 = value_7 + " called on incompatible receiver "
                value_9 = local_t2p_l2539_daa7cef0fa_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_10)
                value_12 = value_11 + ""
                value_13 = value_8 + value_12
                value_14 = value_6 + value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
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

_linked_fn_t2p_rt_core_ts_weakGet_293896____c994e6a483 = False
def fn_t2p_rt_core_ts_weakGet_293896____c994e6a483(state, local_t2p_l2549_8e839331d5_0, local_t2p_l2550_631005aba6_1):
    "Generated function: fn_t2p_rt_core_ts_weakGet_293896____c994e6a483"
    global _linked_fn_t2p_rt_core_ts_weakGet_293896____c994e6a483, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_weakGet_293896____c994e6a483:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_weakGet_293896____c994e6a483 = True
    with state._heap.frame(state, (local_t2p_l2549_8e839331d5_0, local_t2p_l2550_631005aba6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2549_8e839331d5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("get")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2551_8c75d7a2aa_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2551_8c75d7a2aa_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2550_631005aba6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2552_532de5ce98_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2552_532de5ce98_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2552_532de5ce98_12
                value_15 = value_14.tag
                value_16 = value_15 == 7
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2551_8c75d7a2aa_7
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2552_532de5ce98_12
                        if value_20.tag != 7:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_22)
                        state._heap.poll()
                        if not isinstance(value_19, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_19.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                        value_23 = _roots.keep(value_19.entries.get(id(value_21)))
                        if value_23 is None:
                            value_24 = value_22
                        else:
                            value_24 = value_23[1]
                        value_25 = _roots.keep(value_24)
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
                value_26 = local_t2p_l2552_532de5ce98_12
                value_27 = value_26.tag
                value_28 = value_27 == 6
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l2552_532de5ce98_12
                    if value_30.tag != 6:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9(state, value_32)
                    value_29 = value_33
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2551_8c75d7a2aa_7
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l2552_532de5ce98_12
                        if value_37.tag != 6:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        state._heap.poll()
                        if not isinstance(value_36, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_36.check(state._heap, value_38, 1, "t2p: invalid weak-table handle")
                        value_40 = _roots.keep(value_36.entries.get(id(value_38)))
                        if value_40 is None:
                            value_41 = value_39
                        else:
                            value_41 = value_40[1]
                        value_42 = _roots.keep(value_41)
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

_linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179 = False
def fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179(state, local_t2p_l2593_ab8eb839e7_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179"
    global _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179 = True
    with state._heap.frame(state, (local_t2p_l2593_ab8eb839e7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2593_ab8eb839e7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l2593_ab8eb839e7_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                    value_11 = value_10 != 12
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2593_ab8eb839e7_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_13)
                        return value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l2593_ab8eb839e7_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("name")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76(state, value_16, value_17)
                local_t2p_l2594_ea5c1a321f_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2593_ab8eb839e7_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("message")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76(state, value_21, value_22)
                local_t2p_l2595_59b0245e7d_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2594_ea5c1a321f_18
                value_26 = value_25 == ""
                if value_26:
                    try:
                        value_27 = local_t2p_l2595_59b0245e7d_23
                        return value_27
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
                value_28 = local_t2p_l2595_59b0245e7d_23
                value_29 = value_28 == ""
                if value_29:
                    try:
                        value_30 = local_t2p_l2594_ea5c1a321f_18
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
            try:
                value_31 = local_t2p_l2594_ea5c1a321f_18
                value_32 = value_31 + ": "
                value_33 = local_t2p_l2595_59b0245e7d_23
                value_34 = value_32 + value_33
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

_linked_fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc = False
def fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc(state, local_t2p_l2619_66cc41cc57_0, local_t2p_l2620_8127273fb5_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc"
    global _linked_fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_weakMapCall_300198____7c81702ebc = True
    with state._heap.frame(state, (local_t2p_l2619_66cc41cc57_0, local_t2p_l2620_8127273fb5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakMap requires 'new'")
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

_linked_fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c = False
def fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c(state, local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1):
    "Generated function: fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c"
    global _linked_fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapEntries_307958____8ab560604c = True
    with state._heap.frame(state, (local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2696_da3bdc5dc8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("entries")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2696_da3bdc5dc8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("map-entries")
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_8, value_9, value_11)
                _stmt_stack[-1].append(value_12)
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

_linked_fn_t2p_rt_core_ts_objectValues_348032____7692216236 = False
def fn_t2p_rt_core_ts_objectValues_348032____7692216236(state, local_t2p_l3025_5a66676681_0, local_t2p_l3026_e39d08cf0f_1):
    "Generated function: fn_t2p_rt_core_ts_objectValues_348032____7692216236"
    global _linked_fn_t2p_rt_core_ts_objectValues_348032____7692216236, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectValues_348032____7692216236:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectValues_348032____7692216236 = True
    with state._heap.frame(state, (local_t2p_l3025_5a66676681_0, local_t2p_l3026_e39d08cf0f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3026_e39d08cf0f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3027_adbab67ac9_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3027_adbab67ac9_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3027_adbab67ac9_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3028_59a09373aa_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3028_59a09373aa_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = _Vector([], 0)
                        local_t2p_l3029_6d57fe5591_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3029_6d57fe5591_14)
                    value_17 = value_16
                local_t2p_l3030_d0d8ab9b7d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l3030_d0d8ab9b7d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3031_e3ebc8b0f0_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l3031_e3ebc8b0f0_18
                            value_21 = local_t2p_l3028_59a09373aa_12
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
                                value_28 = local_t2p_l3027_adbab67ac9_8
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l3028_59a09373aa_12
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l3031_e3ebc8b0f0_18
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
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(True)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259(state, value_29, value_36, value_37)
                                if value_38:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l3030_d0d8ab9b7d_17
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = local_t2p_l3027_adbab67ac9_8
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l3028_59a09373aa_12
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l3031_e3ebc8b0f0_18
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
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = value_40.capacity
                                        try:
                                            value_40.cells.append(_Cell(value_50))
                                            value_52 = len(value_40.cells)
                                            value_40.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                            if value_40.capacity != value_51:
                                                value_40.owner = object()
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
                                value_53 = local_t2p_l3031_e3ebc8b0f0_18
                                value_54 = value_53 + 1.0
                                local_t2p_l3031_e3ebc8b0f0_18 = value_54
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
                value_55 = local_t2p_l3030_d0d8ab9b7d_17
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_56)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectEntries_348363____301538f54d = False
def fn_t2p_rt_core_ts_objectEntries_348363____301538f54d(state, local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1):
    "Generated function: fn_t2p_rt_core_ts_objectEntries_348363____301538f54d"
    global _linked_fn_t2p_rt_core_ts_objectEntries_348363____301538f54d, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectEntries_348363____301538f54d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectEntries_348363____301538f54d = True
    with state._heap.frame(state, (local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3033_914104506e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3034_9f4bb6f805_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3034_9f4bb6f805_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3035_32874fe6b3_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = _Vector([], 0)
                        local_t2p_l3036_ba51f21126_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3036_ba51f21126_14)
                    value_17 = value_16
                local_t2p_l3037_3ccd2fb82a_17 = value_17
                _roots.scopes[-1].append(local_t2p_l3037_3ccd2fb82a_17)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3038_c15ea71d55_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l3038_c15ea71d55_18
                            value_21 = local_t2p_l3035_32874fe6b3_12.get()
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
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l3034_9f4bb6f805_8.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l3035_32874fe6b3_12.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l3038_c15ea71d55_18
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
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(True)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259(state, value_29, value_36, value_37)
                                if value_38:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l3037_3ccd2fb82a_17
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        def value_41():
                                            nonlocal local_t2p_l3038_c15ea71d55_18
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_42 = local_t2p_l3035_32874fe6b3_12.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l3038_c15ea71d55_18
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
                                                    value_48 = value_47
                                                    value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l3034_9f4bb6f805_8.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = local_t2p_l3035_32874fe6b3_12.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    if value_53 is None:
                                                        raise PortableFault(1, None)
                                                    value_54 = value_53.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l3038_c15ea71d55_18
                                                    value_56 = value_55
                                                    if math.isnan(value_56):
                                                        value_56 = 0
                                                    elif math.isinf(value_56):
                                                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                                    else:
                                                        value_56 = int(value_56)
                                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                                    if value_57 < 0 or value_57 >= len(value_54.cells):
                                                        raise PortableFault(1, None)
                                                    value_58 = value_54.cells[value_57].get()
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _roots.keep(_Vector([value_50, value_61], 2))
                                                    local_t2p_l3039_8ad486381d_62 = _roots.bind(_Cell(value_62))
                                                value_64 = _roots.keep(local_t2p_l3039_8ad486381d_62)
                                                value_65 = value_64
                                            return value_65
                                        value_66 = _roots.keep(value_41())
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = value_40.capacity
                                        try:
                                            value_40.cells.append(_Cell(value_68))
                                            value_70 = len(value_40.cells)
                                            value_40.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                            if value_40.capacity != value_69:
                                                value_40.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_71 = local_t2p_l3038_c15ea71d55_18
                                value_72 = value_71 + 1.0
                                local_t2p_l3038_c15ea71d55_18 = value_72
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
                value_73 = local_t2p_l3037_3ccd2fb82a_17
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_74)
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

_linked_fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47 = False
def fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47(state, local_t2p_l3136_f0667162d2_0, local_t2p_l3137_373920fb86_1, local_t2p_l3138_40c572acc3_2):
    "Generated function: fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47"
    global _linked_fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47 = True
    with state._heap.frame(state, (local_t2p_l3136_f0667162d2_0, local_t2p_l3137_373920fb86_1, local_t2p_l3138_40c572acc3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3136_f0667162d2_0.get()
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l3139_1c128a7f5b_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l3139_1c128a7f5b_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3140_e1b1d42ad3_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3140_e1b1d42ad3_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3140_e1b1d42ad3_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87(state, value_16)
                local_t2p_l3141_d6bdd36336_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3141_d6bdd36336_17
                value_20 = value_19 > 4294967295.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_25)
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
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l3142_26e6b42e41_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l3142_26e6b42e41_27)
                    value_30 = value_29
                local_t2p_l3143_0c6658a7c8_30 = value_30
                _roots.scopes[-1].append(local_t2p_l3143_0c6658a7c8_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3144_61af49c519_31 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_33 = local_t2p_l3144_61af49c519_31
                            value_34 = local_t2p_l3141_d6bdd36336_17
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l3140_e1b1d42ad3_13
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l3144_61af49c519_31
                                            local_t2p_l3145_8fe8ab4370_39 = value_39
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = local_t2p_l3145_8fe8ab4370_39
                                        value_42 = value_41 == 0.0
                                        if value_42:
                                            value_43 = "0"
                                        else:
                                            value_44 = local_t2p_l3145_8fe8ab4370_39
                                            value_45 = _roots.keep(_t2p_float_text(value_44, 64, "Decimal"))
                                            value_43 = value_45
                                        value_46 = _roots.keep(value_43)
                                    value_47 = "" + value_46
                                    value_48 = value_47
                                    value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                    _stmt_stack[-1].append(value_49)
                                    state._heap.poll()
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    local_t2p_l3146_dd96ffb509_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l3143_0c6658a7c8_30
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l3137_373920fb86_1.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = value_55.tag
                                    value_57 = value_56 == 0
                                    if value_57:
                                        value_59 = local_t2p_l3146_dd96ffb509_51.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_58 = value_59
                                    else:
                                        value_60 = local_t2p_l3137_373920fb86_1.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l3138_40c572acc3_2.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        def value_64():
                                            nonlocal local_t2p_l3141_d6bdd36336_17, local_t2p_l3144_61af49c519_31
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_65 = local_t2p_l3146_dd96ffb509_51.get()
                                                    value_66 = _Cell(value_65)
                                                    value_67 = local_t2p_l3144_61af49c519_31
                                                    value_68 = value_67
                                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                                    value_70 = _Cell(value_69)
                                                    value_71 = _Vector([value_66, value_70], 2)
                                                    local_t2p_l3147_4b245c88ca_71 = _roots.bind(_Cell(value_71))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_73 = _roots.keep(local_t2p_l3147_4b245c88ca_71)
                                                value_74 = value_73
                                            return value_74
                                        value_75 = _roots.keep(value_64())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_61, value_63, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_58 = value_77
                                    value_78 = value_54.capacity
                                    try:
                                        value_54.cells.append(_Cell(value_58))
                                        value_79 = len(value_54.cells)
                                        value_54.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                        if value_54.capacity != value_78:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_80 = local_t2p_l3144_61af49c519_31
                                value_81 = value_80 + 1.0
                                local_t2p_l3144_61af49c519_31 = value_81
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
                value_82 = local_t2p_l3143_0c6658a7c8_30
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_83)
                _stmt_stack[-1].append(value_84)
                _roots.operands[0].append(value_84)
                return value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa = False
def fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa(state, local_t2p_l3153_374439c096_0):
    "Generated function: fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa"
    global _linked_fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa = True
    with state._heap.frame(state, (local_t2p_l3153_374439c096_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l3154_7cdae9ef5a_4 = _roots.bind(_Cell(value_4))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3153_374439c096_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 3
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l3154_7cdae9ef5a_4.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l3153_374439c096_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = value_12.tag
                value_14 = value_13 == 2
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3154_7cdae9ef5a_4.value = value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l3153_374439c096_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 == 8
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499(state)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3154_7cdae9ef5a_4.value = value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l3154_7cdae9ef5a_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3153_374439c096_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(21, [value_28])
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_26, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_32)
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

_linked_fn_t2p_rt_core_ts_roundNumber_375181____fd61038037 = False
def fn_t2p_rt_core_ts_roundNumber_375181____fd61038037(state, local_t2p_l3272_6e70aa32de_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_roundNumber_375181____fd61038037"
    global _linked_fn_t2p_rt_core_ts_roundNumber_375181____fd61038037, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_roundNumber_375181____fd61038037:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_roundNumber_375181____fd61038037 = True
    with state._heap.frame(state, (local_t2p_l3272_6e70aa32de_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3272_6e70aa32de_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3272_6e70aa32de_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l3272_6e70aa32de_0.get()
                        return value_9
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
                value_10 = local_t2p_l3272_6e70aa32de_0.get()
                value_11 = value_10 < 0.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l3272_6e70aa32de_0.get()
                    value_14 = -(0.5)
                    value_15 = value_13 >= value_14
                    value_12 = value_15
                if value_12:
                    try:
                        value_16 = -(0.0)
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
                value_17 = local_t2p_l3272_6e70aa32de_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_374827____53837ef41e(state, value_18)
                local_t2p_l3273_93467d3db2_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3272_6e70aa32de_0.get()
                value_22 = local_t2p_l3273_93467d3db2_19
                value_23 = value_21 - value_22
                value_24 = value_23 >= 0.5
                if value_24:
                    value_26 = local_t2p_l3273_93467d3db2_19
                    value_27 = value_26 + 1.0
                    value_25 = value_27
                else:
                    value_28 = local_t2p_l3273_93467d3db2_19
                    value_25 = value_28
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

_linked_fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe = False
def fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe(state, local_t2p_l3300_7db9375bac_0, local_t2p_l3301_3ebd075ef5_1):
    "Generated function: fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe"
    global _linked_fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe = True
    with state._heap.frame(state, (local_t2p_l3300_7db9375bac_0, local_t2p_l3301_3ebd075ef5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                if 0.0 == 0.0:
                    value_4 = float('nan') if value_3 == 0.0 or math.isnan(value_3) else math.copysign(float('inf'), value_3 * math.copysign(1.0, 0.0))
                else:
                    value_4 = value_3 / 0.0
                local_t2p_l3302_0fb35d07b8_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3303_ce5fb1c96b_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3304_8f1b7861fd_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l3304_8f1b7861fd_6
                            value_9 = local_t2p_l3301_3ebd075ef5_1.get()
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
                                value_16 = local_t2p_l3301_3ebd075ef5_1.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l3304_8f1b7861fd_6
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
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_22)
                                local_t2p_l3305_ec3a25ea52_23 = value_23
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l3305_ec3a25ea52_23
                                value_26 = local_t2p_l3305_ec3a25ea52_23
                                value_27 = value_25 != value_26
                                if value_27:
                                    try:
                                        local_t2p_l3303_ce5fb1c96b_5 = True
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
                                value_28 = local_t2p_l3305_ec3a25ea52_23
                                value_29 = local_t2p_l3302_0fb35d07b8_4
                                value_30 = value_28 > value_29
                                value_31 = value_30
                                if not value_30:
                                    value_32 = local_t2p_l3305_ec3a25ea52_23
                                    value_33 = value_32 == 0.0
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l3302_0fb35d07b8_4
                                        value_36 = value_35 == 0.0
                                        value_34 = value_36
                                    value_37 = value_34
                                    if value_34:
                                        value_38 = local_t2p_l3302_0fb35d07b8_4
                                        if value_38 == 0.0:
                                            value_39 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_38))
                                        else:
                                            value_39 = 1.0 / value_38
                                        value_40 = value_39 < 0.0
                                        value_37 = value_40
                                    value_31 = value_37
                                if value_31:
                                    try:
                                        value_41 = local_t2p_l3305_ec3a25ea52_23
                                        local_t2p_l3302_0fb35d07b8_4 = value_41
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
                                value_42 = local_t2p_l3304_8f1b7861fd_6
                                value_43 = value_42 + 1.0
                                local_t2p_l3304_8f1b7861fd_6 = value_43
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
                value_44 = local_t2p_l3303_ce5fb1c96b_5
                if value_44:
                    if 0.0 == 0.0:
                        value_46 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_46 = 0.0 / 0.0
                    value_45 = value_46
                else:
                    value_47 = local_t2p_l3302_0fb35d07b8_4
                    value_45 = value_47
                value_48 = value_45
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                _stmt_stack[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4 = False
def fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4(state, local_t2p_l3418_bb84134dcd_0, local_t2p_l3419_d000d2b686_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4"
    global _linked_fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4 = True
    with state._heap.frame(state, (local_t2p_l3418_bb84134dcd_0, local_t2p_l3419_d000d2b686_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3419_d000d2b686_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3420_a864d23461_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3420_a864d23461_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3420_a864d23461_6
                value_9 = value_8.tag
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3420_a864d23461_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4 = False
def fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4"
    global _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("parseFloat")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_8bbb157562b1.fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c.value = value_9
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_parseFloatCache_15213____51f5f0cc5c.get()
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_core_ts_jsIn_395481____1ba714026b = False
def fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, local_t2p_l3461_0318d228cb_0, local_t2p_l3462_c8c926eca0_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIn_395481____1ba714026b"
    global _linked_fn_t2p_rt_core_ts_jsIn_395481____1ba714026b, unit_232313f05355, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIn_395481____1ba714026b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIn_395481____1ba714026b = True
    with state._heap.frame(state, (local_t2p_l3461_0318d228cb_0, local_t2p_l3462_c8c926eca0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3461_0318d228cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3462_c8c926eca0_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = value_6.tag
                        value_8 = value_7 == 7
                        if value_8:
                            value_9 = "#<Object>"
                        else:
                            value_10 = local_t2p_l3462_c8c926eca0_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_11)
                            value_9 = value_12
                        value_13 = "Cannot use 'in' operator to search for '" + value_9
                        value_14 = local_t2p_l3461_0318d228cb_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_15)
                        value_17 = value_16 + ""
                        value_18 = "' in " + value_17
                        value_19 = value_13 + value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l3461_0318d228cb_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3462_c8c926eca0_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_23, value_27)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2 = False
def fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2(state):
    "Generated function: fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2"
    global _linked_fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorClassCache_14387___i_b50754a2e2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475 = False
def fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475(state):
    "Generated function: fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475"
    global _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14614__72ce8ba475 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_moduleFunctionValues_7114_9ec7a3d195(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionValues_7114_9ec7a3d195"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l9_48b1474cb7_1)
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

_linked_fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5 = False
def fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5(state):
    "Generated function: fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5"
    global _linked_fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolGlobalCache_115711__9840a530c5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_joiningArrays_196648___in_5064dc75a7(state):
    "Generated function: fn_t2p_rt_core_ts_joiningArrays_196648___in_5064dc75a7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l22_ac72df1520_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l22_ac72df1520_1)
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

_linked_fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8 = False
def fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8(state):
    "Generated function: fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8"
    global _linked_fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectGlobalCache_236818_06dc482af8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620 = False
def fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_270226_done___ini_46af50c620 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_270226____b79a92c381(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df = False
def fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272896_done___ini_a11dd474df = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272896____b177684185(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b = False
def fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_273919_done___ini_31566f677b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273919____06eb19a028(state)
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

_linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c = False
def fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c(state):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c"
    global _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2752_f4d1d02a7c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_2)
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

_linked_fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715 = False
def fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_405365_done___ini_1354a0c715 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c(state)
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
