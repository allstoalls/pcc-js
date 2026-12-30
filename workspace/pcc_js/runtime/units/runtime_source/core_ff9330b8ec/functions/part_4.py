# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993 = False
def fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993"
    global _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l108_d9cd7b3475_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_nameBucket_19798____a65db80f3f(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l109_9cb708f1bd_7 = value_7
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l110_ea352cdc7a_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l110_ea352cdc7a_8
                            value_11 = local_t2p_l109_9cb708f1bd_7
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
                                value_18 = local_t2p_l107_4e12ac27c8_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l109_9cb708f1bd_7
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l110_ea352cdc7a_8
                                value_25 = value_24
                                if math.isnan(value_25):
                                    value_25 = 0
                                elif math.isinf(value_25):
                                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                else:
                                    value_25 = int(value_25)
                                value_26 = int(value_25) & ((1 << 64) - 1)
                                if value_26 < 0 or value_26 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_27 = value_23.cells[value_26].get()
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_21.cells[value_29].get()
                                value_31 = local_t2p_l108_d9cd7b3475_1.get()
                                value_32 = value_30 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l109_9cb708f1bd_7
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l110_ea352cdc7a_8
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
                                        return value_38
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
                                value_39 = local_t2p_l110_ea352cdc7a_8
                                value_40 = value_39 + 1.0
                                local_t2p_l110_ea352cdc7a_8 = value_40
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
                value_41 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c = False
def fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, local_t2p_l387_4172b1a838_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c"
    global _linked_fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_wideWrite_54481____27cdf7184c = True
    with state._heap.frame(state, (local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, local_t2p_l387_4172b1a838_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l385_56d5c46ce1_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6 == 3.0
                if value_7:
                    value_9 = local_t2p_l387_4172b1a838_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_10)
                    value_8 = value_11
                else:
                    value_12 = local_t2p_l387_4172b1a838_2.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_13)
                    value_8 = value_14
                local_t2p_l388_6f31287587_14 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l386_24bcf44e94_1.get()
                value_17 = value_16 < 0.0
                if value_17:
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
            try:
                value_18 = local_t2p_l385_56d5c46ce1_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                local_t2p_l389_3da7494dc8_22 = value_22
                _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l385_56d5c46ce1_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = local_t2p_l386_24bcf44e94_1.get()
                value_28 = local_t2p_l385_56d5c46ce1_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypedElementSize_53078__7a53f9ecd9(state, value_31)
                value_33 = value_27 * value_32
                value_34 = value_26 + value_33
                local_t2p_l390_a7b6cdc305_34 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l385_56d5c46ce1_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                value_39 = value_38 < 3.0
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l389_3da7494dc8_22
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l390_a7b6cdc305_34
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l388_6f31287587_14
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_73e301235121.fn_t2p_rt_core_ts_storeWord_53330____7a3a115a99(state, value_41, value_43, value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l388_6f31287587_14
                value_48 = value_47 < 0.0
                if value_48:
                    value_50 = local_t2p_l388_6f31287587_14
                    value_51 = -(value_50)
                    value_49 = value_51
                else:
                    value_52 = local_t2p_l388_6f31287587_14
                    value_49 = value_52
                local_t2p_l391_0a6d4143c5_52 = value_49
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l392_0156687b58_53 = 1023.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l393_684f42a4bb_54 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_56 = local_t2p_l388_6f31287587_14
                value_57 = local_t2p_l388_6f31287587_14
                value_58 = value_56 != value_57
                if value_58:
                    try:
                        local_t2p_l392_0156687b58_53 = 2047.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l393_684f42a4bb_54 = 0.5
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l391_0a6d4143c5_52 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_59 = local_t2p_l391_0a6d4143c5_52
                        if 0.0 == 0.0:
                            value_60 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_60 = 1.0 / 0.0
                        value_61 = value_59 == value_60
                        if value_61:
                            try:
                                local_t2p_l392_0156687b58_53 = 2047.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l391_0a6d4143c5_52
                                value_63 = value_62 == 0.0
                                if value_63:
                                    try:
                                        local_t2p_l392_0156687b58_53 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_64 = local_t2p_l391_0a6d4143c5_52
                                                value_65 = value_64 >= 2.0
                                                value_66 = value_65
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_66:
                                                break
                                            try:
                                                def value_67():
                                                    nonlocal local_t2p_l388_6f31287587_14, local_t2p_l390_a7b6cdc305_34, local_t2p_l391_0a6d4143c5_52, local_t2p_l392_0156687b58_53, local_t2p_l393_684f42a4bb_54
                                                    try:
                                                        value_68 = local_t2p_l391_0a6d4143c5_52
                                                        if 2.0 == 0.0:
                                                            value_69 = float('nan') if value_68 == 0.0 or math.isnan(value_68) else math.copysign(float('inf'), value_68 * math.copysign(1.0, 2.0))
                                                        else:
                                                            value_69 = value_68 / 2.0
                                                        local_t2p_l391_0a6d4143c5_52 = value_69
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_70 = local_t2p_l392_0156687b58_53
                                                        value_71 = value_70 + 1.0
                                                        local_t2p_l392_0156687b58_53 = value_71
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_67()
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
                                        while True:
                                            try:
                                                value_72 = local_t2p_l391_0a6d4143c5_52
                                                value_73 = value_72 < 1.0
                                                value_74 = value_73
                                                if value_73:
                                                    value_75 = local_t2p_l392_0156687b58_53
                                                    value_76 = value_75 > 1.0
                                                    value_74 = value_76
                                                value_77 = value_74
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_77:
                                                break
                                            try:
                                                def value_78():
                                                    nonlocal local_t2p_l388_6f31287587_14, local_t2p_l390_a7b6cdc305_34, local_t2p_l391_0a6d4143c5_52, local_t2p_l392_0156687b58_53, local_t2p_l393_684f42a4bb_54
                                                    try:
                                                        value_79 = local_t2p_l391_0a6d4143c5_52
                                                        value_80 = value_79 * 2.0
                                                        local_t2p_l391_0a6d4143c5_52 = value_80
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_81 = local_t2p_l392_0156687b58_53
                                                        value_82 = value_81 - 1.0
                                                        local_t2p_l392_0156687b58_53 = value_82
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_78()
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
                                        value_83 = local_t2p_l391_0a6d4143c5_52
                                        value_84 = value_83 < 1.0
                                        if value_84:
                                            def value_85():
                                                nonlocal local_t2p_l388_6f31287587_14, local_t2p_l390_a7b6cdc305_34, local_t2p_l391_0a6d4143c5_52, local_t2p_l392_0156687b58_53, local_t2p_l393_684f42a4bb_54
                                                try:
                                                    local_t2p_l392_0156687b58_53 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_86 = local_t2p_l391_0a6d4143c5_52
                                                    local_t2p_l393_684f42a4bb_54 = value_86
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_85()
                                        else:
                                            def value_87():
                                                nonlocal local_t2p_l388_6f31287587_14, local_t2p_l390_a7b6cdc305_34, local_t2p_l391_0a6d4143c5_52, local_t2p_l392_0156687b58_53, local_t2p_l393_684f42a4bb_54
                                                try:
                                                    value_88 = local_t2p_l391_0a6d4143c5_52
                                                    value_89 = value_88 - 1.0
                                                    local_t2p_l393_684f42a4bb_54 = value_89
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_87()
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l393_684f42a4bb_54
                value_91 = value_90 * 4503599627370496.0
                local_t2p_l394_ee865972b1_91 = value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_93 = local_t2p_l394_ee865972b1_91
                if 4294967296.0 == 0.0:
                    value_94 = float('nan')
                else:
                    try:
                        value_94 = math.fmod(value_93, 4294967296.0)
                    except ValueError:
                        value_94 = float('nan')
                local_t2p_l395_a63f6b0a08_94 = value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l389_3da7494dc8_22
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l390_a7b6cdc305_34
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l395_a63f6b0a08_94
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_73e301235121.fn_t2p_rt_core_ts_storeWord_53330____7a3a115a99(state, value_97, value_99, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l389_3da7494dc8_22
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l390_a7b6cdc305_34
                value_106 = value_105 + 4.0
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l394_ee865972b1_91
                value_109 = local_t2p_l395_a63f6b0a08_94
                value_110 = value_108 - value_109
                if 4294967296.0 == 0.0:
                    value_111 = float('nan') if value_110 == 0.0 or math.isnan(value_110) else math.copysign(float('inf'), value_110 * math.copysign(1.0, 4294967296.0))
                else:
                    value_111 = value_110 / 4294967296.0
                value_112 = local_t2p_l392_0156687b58_53
                value_113 = value_112 * 1048576.0
                value_114 = value_111 + value_113
                value_115 = local_t2p_l388_6f31287587_14
                value_116 = value_115 < 0.0
                value_117 = value_116
                if not value_116:
                    value_118 = local_t2p_l388_6f31287587_14
                    value_119 = value_118 == 0.0
                    value_120 = value_119
                    if value_119:
                        value_121 = local_t2p_l388_6f31287587_14
                        if value_121 == 0.0:
                            value_122 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_121))
                        else:
                            value_122 = 1.0 / value_121
                        value_123 = value_122 < 0.0
                        value_120 = value_123
                    value_117 = value_120
                if value_117:
                    value_124 = 2147483648.0
                else:
                    value_124 = 0.0
                value_125 = value_114 + value_124
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_73e301235121.fn_t2p_rt_core_ts_storeWord_53330____7a3a115a99(state, value_104, value_107, value_126)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28 = False
def fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, local_t2p_l447_55e12650b7_3, local_t2p_l448_5962b1b3fa_4, local_t2p_l449_a4336b834a_5, local_t2p_l450_ac16e4845a_6, local_t2p_l451_be64301109_7):
    "Generated function: fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28"
    global _linked_fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28 = True
    with state._heap.frame(state, (local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, local_t2p_l447_55e12650b7_3, local_t2p_l448_5962b1b3fa_4, local_t2p_l449_a4336b834a_5, local_t2p_l450_ac16e4845a_6, local_t2p_l451_be64301109_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l444_0c7325cf67_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 != 7
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l444_0c7325cf67_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                    value_18 = value_17 != 3
                    value_12 = value_18
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: missing array length descriptor")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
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
                value_21 = local_t2p_l444_0c7325cf67_0.get()
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                if value_24.tag != 3:
                    raise PortableFault(1, None)
                value_25 = value_24.cells[2].get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                local_t2p_l452_bb5b1c697e_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l445_8af2c7bced_1.get()
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l446_a340583acc_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_31)
                        local_t2p_l452_bb5b1c697e_27 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l452_bb5b1c697e_27
                        value_34 = local_t2p_l446_a340583acc_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_35)
                        value_37 = value_33 != value_36
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_40)
                                value_41 = fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_39, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_42)
                                _stmt_stack[-1].append(value_43)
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
                value_44 = local_t2p_l444_0c7325cf67_0.get()
                if value_44.tag != 7:
                    raise PortableFault(1, None)
                value_45 = value_44._read(0)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                if value_47.tag != 3:
                    raise PortableFault(1, None)
                value_48 = value_47.cells[2].get()
                local_t2p_l453_89415d9cf4_48 = value_48
                _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_48)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l451_be64301109_7.get()
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l449_a4336b834a_5.get()
                    value_51 = value_52
                value_53 = value_51
                if not value_51:
                    value_54 = local_t2p_l450_ac16e4845a_6.get()
                    value_53 = value_54
                value_55 = value_53
                if not value_53:
                    value_56 = local_t2p_l453_89415d9cf4_48
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[4].get() if value_57._addressed & (1 << 4) else value_57._fields[4])
                    value_59 = not (value_58)
                    value_60 = value_59
                    if value_59:
                        value_61 = local_t2p_l447_55e12650b7_3.get()
                        value_62 = value_61
                        if value_61:
                            value_63 = local_t2p_l448_5962b1b3fa_4.get()
                            value_62 = value_63
                        value_64 = value_62
                        if not value_62:
                            value_65 = local_t2p_l445_8af2c7bced_1.get()
                            value_66 = value_65
                            if value_65:
                                value_67 = local_t2p_l452_bb5b1c697e_27
                                value_68 = local_t2p_l453_89415d9cf4_48
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                _stmt_stack[-1].append(value_69)
                                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                value_71 = value_67 != value_70
                                value_66 = value_71
                            value_64 = value_66
                        value_60 = value_64
                    value_55 = value_60
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_72 = _Cell("Cannot redefine property: length")
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                    except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l445_8af2c7bced_1.get()
                if value_74:
                    value_76 = local_t2p_l444_0c7325cf67_0.get()
                    _stmt_stack[-1].append(value_76)
                    if value_76.tag != 7:
                        raise PortableFault(1, None)
                    value_77 = value_76._read(0)
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l452_bb5b1c697e_27
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72(state, value_78, value_80)
                    value_75 = value_81
                else:
                    value_82 = -(1.0)
                    value_75 = value_82
                local_t2p_l454_5c168e2a85_82 = value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l447_55e12650b7_3.get()
                value_85 = value_84
                if value_84:
                    value_86 = local_t2p_l448_5962b1b3fa_4.get()
                    value_87 = not (value_86)
                    value_85 = value_87
                if value_85:
                    try:
                        value_88 = None
                        try:
                            value_90 = local_t2p_l453_89415d9cf4_48
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_89 = value_91
                        except PortableFault as value_92:
                            value_88 = value_92
                            value_89 = None
                        if value_88 is not None:
                            raise value_88
                        value_89._cell(4).value = False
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
                value_93 = local_t2p_l454_5c168e2a85_82
                value_94 = value_93 >= 0.0
                if value_94:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_95 = local_t2p_l454_5c168e2a85_82
                                local_t2p_l455_0676711305_95 = value_95
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_97 = local_t2p_l455_0676711305_95
                            value_98 = value_97 == 0.0
                            if value_98:
                                value_99 = "0"
                            else:
                                value_100 = local_t2p_l455_0676711305_95
                                value_101 = _roots.keep(_t2p_float_text(value_100, 64, "Decimal"))
                                value_99 = value_101
                            value_102 = _roots.keep(value_99)
                        value_103 = value_102 + "' of [object Array]"
                        value_104 = "Cannot delete property '" + value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        _roots.operands[0].append(value_106)
                        return value_106
                    except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l444_0c7325cf67_0.get()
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

_linked_fn_t2p_rt_core_ts_jsIsArray_65896____b400271095 = False
def fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, local_t2p_l493_fa8f39ed4f_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsArray_65896____b400271095"
    global _linked_fn_t2p_rt_core_ts_jsIsArray_65896____b400271095, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsIsArray_65896____b400271095:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsIsArray_65896____b400271095 = True
    with state._heap.frame(state, (local_t2p_l493_fa8f39ed4f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l493_fa8f39ed4f_0.get()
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
                value_5 = local_t2p_l493_fa8f39ed4f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_1ace6f09ebc9cd(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l493_fa8f39ed4f_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("IsArray")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_17)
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
                value_19 = local_t2p_l493_fa8f39ed4f_0.get()
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                value_23 = _storage._read_tag_1ace6f09ebc9cd(value_22, None)
                value_24 = value_23 == 3
                return value_24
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

_linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4 = False
def fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, local_t2p_l527_e0c5459c24_2, local_t2p_l528_c499f3437c_3, local_t2p_l529_e1ecbfe862_4, local_t2p_l530_ba9203539e_5, local_t2p_l531_fc838e851f_6):
    "Generated function: fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4"
    global _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4 = True
    with state._heap.frame(state, (local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, local_t2p_l527_e0c5459c24_2, local_t2p_l528_c499f3437c_3, local_t2p_l529_e1ecbfe862_4, local_t2p_l530_ba9203539e_5, local_t2p_l531_fc838e851f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l525_a3d70e171d_0.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_9, value_11)
                local_t2p_l532_691e756ac2_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l532_691e756ac2_12
                value_15 = value_14 >= 0.0
                if value_15:
                    try:
                        value_16 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = local_t2p_l532_691e756ac2_12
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
                        _roots.operands[0].append(value_21)
                        return value_21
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
                value_22 = local_t2p_l526_573d1a5220_1.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l527_e0c5459c24_2.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l528_c499f3437c_3.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l529_e1ecbfe862_4.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l530_ba9203539e_5.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l531_fc838e851f_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_23, value_25, value_27, value_29, value_31, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l533_ecda6dd5e5_34 = value_34
                _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l525_a3d70e171d_0.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l533_ecda6dd5e5_34
                value_44 = value_42.capacity
                try:
                    value_42.cells.append(_Cell(value_43))
                    value_45 = len(value_42.cells)
                    value_42.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                    if value_42.capacity != value_44:
                        value_42.owner = object()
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
                value_46 = local_t2p_l533_ecda6dd5e5_34
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641 = False
def fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641(state, local_t2p_l614_a15f3c9119_0, local_t2p_l615_35d3ad9da5_1, local_t2p_l616_95e6760c10_2):
    "Generated function: fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641"
    global _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641 = True
    with state._heap.frame(state, (local_t2p_l614_a15f3c9119_0, local_t2p_l615_35d3ad9da5_1, local_t2p_l616_95e6760c10_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l616_95e6760c10_2.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l614_a15f3c9119_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_generatorIteratorBoundary_6e6c29258c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_generatorIteratorBoundary_6e6c29258c, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_generatorIteratorBoundary_6e6c29258c), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l615_35d3ad9da5_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(5, [value_9, value_12, value_13, value_15])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = value_18
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                _stmt_stack[-1].append(value_20)
                local_t2p_l617_d121c3d9aa_20 = value_20
                _roots.scopes[-1].append(local_t2p_l617_d121c3d9aa_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("source generator instance")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                _stmt_stack[-1].append(value_27)
                local_t2p_l618_d76d2823e2_27 = value_27
                _roots.scopes[-1].append(local_t2p_l618_d76d2823e2_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l617_d121c3d9aa_20
                value_30 = value_29.tag
                value_31 = value_30 != 7
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_32)
                        state._heap.poll()
                        _roots.operands[0].append(value_32)
                        return value_32
                    except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l617_d121c3d9aa_20
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l614_a15f3c9119_0.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_35, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l617_d121c3d9aa_20
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l618_d76d2823e2_27
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_42, value_43, value_45, value_46, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l617_d121c3d9aa_20
                if value_50.tag != 7:
                    raise PortableFault(1, None)
                value_51 = value_50._read(0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l616_95e6760c10_2.get()
                if value_53:
                    value_54 = "AsyncGeneratorFunction.instance"
                else:
                    value_54 = "GeneratorFunction.instance"
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_52, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l617_d121c3d9aa_20
                _roots.operands[0].append(value_57)
                return value_57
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

_linked_fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765 = False
def fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, local_t2p_l651_34cfb1359f_0, local_t2p_l652_5894f26a25_1, local_t2p_l653_07b27e793e_2):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765"
    global _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765 = True
    with state._heap.frame(state, (local_t2p_l651_34cfb1359f_0, local_t2p_l652_5894f26a25_1, local_t2p_l653_07b27e793e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l651_34cfb1359f_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l653_07b27e793e_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l654_678a640f03_8 = value_8
                _roots.scopes[-1].append(local_t2p_l654_678a640f03_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l654_678a640f03_8
                value_11 = value_10.tag
                value_12 = value_11 == 7
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l654_678a640f03_8
                            if value_15.tag != 7:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_14 = value_17
                        except PortableFault as value_18:
                            value_13 = value_18
                            value_14 = None
                        value_19 = local_t2p_l651_34cfb1359f_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l653_07b27e793e_2.get()
                        value_22 = _Cell(value_21)
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, [value_20, value_22])
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(5).value = _storage._store_1ace6f09ebc9cd(value_14._cell(5).value, value_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l654_678a640f03_8
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("length")
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l652_5894f26a25_1.get()
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_26, value_27, value_31, value_32, value_33, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l654_678a640f03_8
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23 = False
def fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23(state, local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1, local_t2p_l679_59386d15de_2, local_t2p_l680_60d4bff0cf_3):
    "Generated function: fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23"
    global _linked_fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23, unit_232313f05355, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23 = True
    with state._heap.frame(state, (local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1, local_t2p_l679_59386d15de_2, local_t2p_l680_60d4bff0cf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l679_59386d15de_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    value_9 = local_t2p_l679_59386d15de_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_8 = value_9
                else:
                    value_10 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_11,))
                    _stmt_stack[-1].append(value_12)
                    value_8 = value_12
                local_t2p_l681_68a5fc9c41_12 = value_8
                _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l681_68a5fc9c41_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l677_94601467aa_0.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l678_6c87c6a3ff_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l679_59386d15de_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(11, [value_17, value_19, value_21])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_15, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = value_24
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_25,))
                _stmt_stack[-1].append(value_26)
                local_t2p_l682_ba80ab6d2f_26 = value_26
                _roots.scopes[-1].append(local_t2p_l682_ba80ab6d2f_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l682_ba80ab6d2f_26
                if value_28.tag != 7:
                    raise PortableFault(1, None)
                value_29 = value_28._read(0)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("name")
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l677_94601467aa_0.get()
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_30, value_31, value_35, value_36, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l682_ba80ab6d2f_26
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l680_60d4bff0cf_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = value_44
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_45,))
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_42, value_43, value_47, value_48, value_49, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l680_60d4bff0cf_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("constructor")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l682_ba80ab6d2f_26
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_53, value_54, value_56, value_57, value_58, value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l682_ba80ab6d2f_26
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

def fn_t2p_rt_core_ts_jsSuperConstruct_96858____0977d747d1(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstruct_96858____0977d747d1"
    with state._heap.frame(state, (local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l744_2ee26dfba0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l745_f8b0d923a9_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, value_5, value_7, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5 = False
def fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5 = True
    with state._heap.frame(state, (local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l746_59fb67cb5d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l746_59fb67cb5d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l746_59fb67cb5d_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l746_59fb67cb5d_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                            value_18 = _storage._copy_1ace6f09ebc9cd(value_17, False)
                            local_t2p_l750_a99328a5cb_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l750_a99328a5cb_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l750_a99328a5cb_18
                            value_21 = _storage._read_tag_1ace6f09ebc9cd(value_20, _roots.operands[-1])
                            value_22 = value_21 == 6
                            if value_22:
                                _stmt_stack.append([])
                                try:
                                    value_23 = _Cell("t2p: bound super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l750_a99328a5cb_18
                            value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                            value_27 = value_26 == 5
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = _Cell("t2p: source function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l750_a99328a5cb_18
                            value_31 = _storage._read_tag_1ace6f09ebc9cd(value_30, _roots.operands[-1])
                            value_32 = value_31 == 10
                            if value_32:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l750_a99328a5cb_18
                                    if value_33.tag != 10:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.cells[2].get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l747_6887dac200_1.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l748_c69dc87999_2.get()
                                    _stmt_stack[-1].append(value_36)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_34.invoke(value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l747_6887dac200_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100266____109d815536(state, value_38, value_40)
                                except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l750_a99328a5cb_18
                            value_43 = _storage._read_tag_1ace6f09ebc9cd(value_42, _roots.operands[-1])
                            value_44 = value_43 == 11
                            if value_44:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l750_a99328a5cb_18
                                    if value_45.tag != 11:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.cells[1].get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l747_6887dac200_1.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l748_c69dc87999_2.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l749_43b5bcfde9_3.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_46.invoke(value_47, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l747_6887dac200_1.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100266____109d815536(state, value_51, value_53)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_55 = _Cell("Super constructor is not a constructor")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_55)
                _stmt_stack[-1].append(value_56)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, local_t2p_l759_cb36c8a1f3_4):
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b"
    with state._heap.frame(state, (local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, local_t2p_l759_cb36c8a1f3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l755_ee96717f92_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l756_af3588b420_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l757_7ae637eae5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l758_dbb6fcd482_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l759_cb36c8a1f3_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2(state, value_7, value_9, value_11, value_13, value_15, value_16)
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

_linked_fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2 = False
def fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4, local_t2p_l765_375e29e749_5):
    "Generated function: fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2"
    global _linked_fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2 = True
    with state._heap.frame(state, (local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4, local_t2p_l765_375e29e749_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l760_affd952862_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l763_8a8c0ae1d2_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l760_affd952862_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l760_affd952862_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l760_affd952862_0.get()
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                            value_23 = _storage._copy_1ace6f09ebc9cd(value_22, False)
                            local_t2p_l766_b9767ceb6a_23 = _roots.bind(_Cell(value_23))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l766_b9767ceb6a_23.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                            value_27 = value_26 == 11
                            if value_27:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l766_b9767ceb6a_23.get()
                                        _stmt_stack[-1].append(value_28)
                                        if value_28.tag != 11:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.cells[1].get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l761_f1fa3d661f_1.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l762_958dc011ef_2.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l764_cc48d4c60a_4.get()
                                        _stmt_stack[-1].append(value_32)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_29.invoke(value_30, value_31, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        local_t2p_l767_4e0b331f2b_33 = value_33
                                        _roots.scopes[-1].append(local_t2p_l767_4e0b331f2b_33)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l767_4e0b331f2b_33
                                        value_36 = value_35.tag
                                        value_37 = value_36 == 7
                                        if value_37:
                                            value_39 = local_t2p_l767_4e0b331f2b_33
                                            value_38 = value_39
                                        else:
                                            value_40 = local_t2p_l761_f1fa3d661f_1.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_38 = value_40
                                        _roots.operands[0].append(value_38)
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
                            value_41 = local_t2p_l766_b9767ceb6a_23.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _storage._read_tag_1ace6f09ebc9cd(value_41, _roots.operands[-1])
                            value_43 = value_42 == 10
                            if value_43:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_44 = local_t2p_l766_b9767ceb6a_23.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44.tag != 10:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.cells[2].get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l761_f1fa3d661f_1.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l762_958dc011ef_2.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_45.invoke(value_46, value_47)
                                        _stmt_stack[-1].append(value_48)
                                        local_t2p_l768_78a200b398_48 = value_48
                                        _roots.scopes[-1].append(local_t2p_l768_78a200b398_48)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = local_t2p_l768_78a200b398_48
                                        value_51 = value_50.tag
                                        value_52 = value_51 == 7
                                        if value_52:
                                            value_54 = local_t2p_l768_78a200b398_48
                                            value_53 = value_54
                                        else:
                                            value_55 = local_t2p_l761_f1fa3d661f_1.get()
                                            _stmt_stack[-1].append(value_55)
                                            value_53 = value_55
                                        _roots.operands[0].append(value_53)
                                        return value_53
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_56 = local_t2p_l766_b9767ceb6a_23.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _storage._read_tag_1ace6f09ebc9cd(value_56, _roots.operands[-1])
                            value_58 = value_57 == 5
                            if value_58:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l766_b9767ceb6a_23.get()
                                        _stmt_stack[-1].append(value_59)
                                        if value_59.tag != 5:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.cells[2].get()
                                        value_61 = not (value_60)
                                        if value_61:
                                            def value_62():
                                                with _roots.heap.statement_context:
                                                    value_63 = local_t2p_l766_b9767ceb6a_23.get()
                                                    _stmt_stack[-1].append(value_63)
                                                    if value_63.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_64 = value_63.cells[0].get()
                                                    value_65 = "Super constructor " + value_64
                                                    value_66 = value_65 + " of anonymous class is not a constructor"
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                _stmt_stack.append([])
                                                try:
                                                    value_69 = local_t2p_l761_f1fa3d661f_1.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    _roots.operands[0].append(value_69)
                                                    return (value_69,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_62()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_70 = local_t2p_l765_375e29e749_5.get()
                                        value_71 = not (value_70)
                                        value_72 = value_71
                                        if value_71:
                                            value_73 = local_t2p_l761_f1fa3d661f_1.get()
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = value_73.tag
                                            value_75 = value_74 != 7
                                            value_76 = value_75
                                            if not value_75:
                                                value_77 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = value_77.tag
                                                value_79 = value_78 != 7
                                                value_76 = value_79
                                            value_80 = value_76
                                            if not value_76:
                                                value_81 = local_t2p_l761_f1fa3d661f_1.get()
                                                _stmt_stack[-1].append(value_81)
                                                if value_81.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_82 = value_81._read(0)
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell("prototype")
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_85, value_90)
                                                value_92 = not (value_91)
                                                value_80 = value_92
                                            value_72 = value_80
                                        if value_72:
                                            def value_93():
                                                _stmt_stack.append([])
                                                try:
                                                    value_94 = _Cell("t2p: source function super construction under a further subclass needs its original newTarget")
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    _roots.operands[0].append(value_95)
                                                    return (value_95,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_93()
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
                                        value_96 = local_t2p_l766_b9767ceb6a_23.get()
                                        _stmt_stack[-1].append(value_96)
                                        if value_96.tag != 5:
                                            raise PortableFault(1, None)
                                        value_97 = value_96.cells[1].get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = local_t2p_l760_affd952862_0.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = local_t2p_l764_cc48d4c60a_4.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = local_t2p_l761_f1fa3d661f_1.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = local_t2p_l762_958dc011ef_2.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_97.invoke(value_98, value_99, value_100, value_101)
                                        _stmt_stack[-1].append(value_102)
                                        local_t2p_l769_9461ad846f_102 = value_102
                                        _roots.scopes[-1].append(local_t2p_l769_9461ad846f_102)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_104 = local_t2p_l769_9461ad846f_102
                                        value_105 = value_104.tag
                                        value_106 = value_105 == 7
                                        if value_106:
                                            value_108 = local_t2p_l769_9461ad846f_102
                                            value_107 = value_108
                                        else:
                                            value_109 = local_t2p_l761_f1fa3d661f_1.get()
                                            _stmt_stack[-1].append(value_109)
                                            value_107 = value_109
                                        _roots.operands[0].append(value_107)
                                        return value_107
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_110 = local_t2p_l766_b9767ceb6a_23.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = _storage._read_tag_1ace6f09ebc9cd(value_110, _roots.operands[-1])
                            value_112 = value_111 == 6
                            if value_112:
                                _stmt_stack.append([])
                                try:
                                    value_113 = _Cell("t2p: function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    _roots.operands[0].append(value_114)
                                    return value_114
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_115 = _Cell("t2p: this superclass needs its original construct/newTarget protocol")
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_115)
                            _stmt_stack[-1].append(value_116)
                            _roots.operands[0].append(value_116)
                            return value_116
                        except (_Return, _Thrown) as _stmt_error:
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
                value_117 = _Cell("t2p: nonconstructible superclass invocation needs its original diagnostic")
                _stmt_stack[-1].append(value_117)
                value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_117)
                _stmt_stack[-1].append(value_118)
                _roots.operands[0].append(value_118)
                return value_118
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6 = False
def fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6(state, local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1):
    "Generated function: fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6"
    global _linked_fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6 = True
    with state._heap.frame(state, (local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l796_5bc983b448_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l797_4bfa0013d6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967(state, value_4, value_6)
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l796_5bc983b448_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l796_5bc983b448_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 7:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l796_5bc983b448_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l798_4cfe301086_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l798_4cfe301086_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_core_ts_errorToString_113678____676516945f(state, value_15, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b(state, value_13, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l796_5bc983b448_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("Error.instance")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_26, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_errorToString_113678____676516945f = False
def fn_t2p_rt_core_ts_errorToString_113678____676516945f(state, local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1):
    "Generated function: fn_t2p_rt_core_ts_errorToString_113678____676516945f"
    global _linked_fn_t2p_rt_core_ts_errorToString_113678____676516945f, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_errorToString_113678____676516945f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_errorToString_113678____676516945f = True
    with state._heap.frame(state, (local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l854_15d1a88b43_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("name")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l856_5b0935ece8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l856_5b0935ece8_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l854_15d1a88b43_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("message")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l857_d26d744a14_11 = value_11
                _roots.scopes[-1].append(local_t2p_l857_d26d744a14_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l856_5b0935ece8_6
                value_14 = value_13.tag
                value_15 = value_14 == 0
                if value_15:
                    value_16 = "Error"
                else:
                    value_17 = local_t2p_l856_5b0935ece8_6
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_18)
                    value_16 = value_19
                local_t2p_l858_b94bc366e1_19 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l857_d26d744a14_11
                value_22 = value_21.tag
                value_23 = value_22 == 0
                if value_23:
                    value_24 = ""
                else:
                    value_25 = local_t2p_l857_d26d744a14_11
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_26)
                    value_24 = value_27
                local_t2p_l859_766004e18a_27 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l858_b94bc366e1_19
                value_30 = value_29 == ""
                if value_30:
                    try:
                        value_31 = local_t2p_l859_766004e18a_27
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l859_766004e18a_27
                value_35 = value_34 == ""
                if value_35:
                    try:
                        value_36 = local_t2p_l858_b94bc366e1_19
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l858_b94bc366e1_19
                value_40 = "" + value_39
                value_41 = local_t2p_l859_766004e18a_27
                value_42 = value_41 + ""
                value_43 = ": " + value_42
                value_44 = value_40 + value_43
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38 = False
def fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38"
    global _linked_fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38 = True
    with state._heap.frame(state, (local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l861_4b34706d3a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l862_a313879781_1.get()
                        value_6 = value_5
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l863_185c50f04b_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l863_185c50f04b_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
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

_linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1 = False
def fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1(state, local_t2p_l932_91bedf4b7a_0, local_t2p_l933_33669da8e1_1):
    "Generated function: fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1"
    global _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_124_533d1bf8f1 = True
    with state._heap.frame(state, (local_t2p_l932_91bedf4b7a_0, local_t2p_l933_33669da8e1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l932_91bedf4b7a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l933_33669da8e1_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617 = False
def fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617(state, local_t2p_l1012_d9641f60b9_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617"
    global _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_133613_dcfb019617 = True
    with state._heap.frame(state, (local_t2p_l1012_d9641f60b9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1012_d9641f60b9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 2
                if value_4:
                    try:
                        value_5 = local_t2p_l1012_d9641f60b9_0.get()
                        if value_5.tag != 2:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = _Cell("t2p: a value the compiler types as boolean is not a boolean")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2 = False
def fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, local_t2p_l1031_6529ea265b_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2"
    global _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2 = True
    with state._heap.frame(state, (local_t2p_l1031_6529ea265b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1031_6529ea265b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_3)
                local_t2p_l1032_ef2c76b35d_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1032_ef2c76b35d_4
                value_7 = local_t2p_l1032_ef2c76b35d_4
                value_8 = value_6 != value_7
                if value_8:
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
                value_9 = local_t2p_l1032_ef2c76b35d_4
                if 0.0 == 0.0:
                    value_10 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_10 = 1.0 / 0.0
                value_11 = value_9 == value_10
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l1032_ef2c76b35d_4
                    value_14 = -(1.0)
                    if 0.0 == 0.0:
                        value_15 = float('nan') if value_14 == 0.0 or math.isnan(value_14) else math.copysign(float('inf'), value_14 * math.copysign(1.0, 0.0))
                    else:
                        value_15 = value_14 / 0.0
                    value_16 = value_13 == value_15
                    value_12 = value_16
                if value_12:
                    try:
                        value_17 = local_t2p_l1032_ef2c76b35d_4
                        return value_17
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
                value_18 = local_t2p_l1032_ef2c76b35d_4
                value_19 = local_t2p_l1032_ef2c76b35d_4
                if 1.0 == 0.0:
                    value_20 = float('nan')
                else:
                    try:
                        value_20 = math.fmod(value_19, 1.0)
                    except ValueError:
                        value_20 = float('nan')
                value_21 = value_18 - value_20
                return value_21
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

_linked_fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f = False
def fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f(state, local_t2p_l1066_a9cef2f0ee_0):
    "Generated function: fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f"
    global _linked_fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f, unit_73e301235121, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f = True
    with state._heap.frame(state, (local_t2p_l1066_a9cef2f0ee_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1066_a9cef2f0ee_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1067_c3e4b71e2a_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1067_c3e4b71e2a_5)
                    value_8 = value_7
                local_t2p_l1068_9c6f4a6a20_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1069_35e641afb9_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l1068_9c6f4a6a20_8.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l1070_222e61ecf2_15 = value_15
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
                        value_17 = local_t2p_l1069_35e641afb9_9
                        value_18 = local_t2p_l1070_222e61ecf2_15
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l1068_9c6f4a6a20_8.get()
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1069_35e641afb9_9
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
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_27)
                            value_20 = value_28
                        value_29 = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_29:
                        break
                    try:
                        try:
                            value_30 = local_t2p_l1069_35e641afb9_9
                            value_31 = value_30 + 1.0
                            local_t2p_l1069_35e641afb9_9 = value_31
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
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1070_222e61ecf2_15
                        value_33 = local_t2p_l1069_35e641afb9_9
                        value_34 = value_32 > value_33
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l1068_9c6f4a6a20_8.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l1070_222e61ecf2_15
                            value_39 = value_38 - 1.0
                            value_40 = value_39
                            if math.isnan(value_40):
                                value_40 = 0
                            elif math.isinf(value_40):
                                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                            else:
                                value_40 = int(value_40)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            if value_41 < 0 or value_41 >= len(value_37.cells):
                                raise PortableFault(1, None)
                            value_42 = value_37.cells[value_41].get()
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_43)
                            value_35 = value_44
                        value_45 = value_35
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_45:
                        break
                    try:
                        try:
                            value_46 = local_t2p_l1070_222e61ecf2_15
                            value_47 = value_46 - 1.0
                            local_t2p_l1070_222e61ecf2_15 = value_47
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
                value_48 = local_t2p_l1069_35e641afb9_9
                value_49 = local_t2p_l1070_222e61ecf2_15
                value_50 = value_48 == value_49
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            try:
                                value_52 = _Cell(0.0)
                                value_53 = _Vector([value_52], 1)
                                local_t2p_l1071_f0f9021633_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l1071_f0f9021633_53)
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_73e301235121.fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb(state, value_51, value_57)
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
            try:
                local_t2p_l1072_381d99d455_58 = 10.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1073_d3f4cd62d8_59 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_61 = local_t2p_l1070_222e61ecf2_15
                value_62 = local_t2p_l1069_35e641afb9_9
                value_63 = value_61 - value_62
                value_64 = value_63 > 2.0
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l1068_9c6f4a6a20_8.get()
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1069_35e641afb9_9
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
                    value_72 = value_71 == 48.0
                    value_65 = value_72
                value_73 = value_65
                if value_65:
                    value_74 = local_t2p_l1068_9c6f4a6a20_8.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1069_35e641afb9_9
                    value_77 = value_76 + 1.0
                    value_78 = value_77
                    if math.isnan(value_78):
                        value_78 = 0
                    elif math.isinf(value_78):
                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                    else:
                        value_78 = int(value_78)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    if value_79 < 0 or value_79 >= len(value_75.cells):
                        raise PortableFault(1, None)
                    value_80 = value_75.cells[value_79].get()
                    value_81 = value_80 == 120.0
                    value_82 = value_81
                    if not value_81:
                        value_83 = local_t2p_l1068_9c6f4a6a20_8.get()
                        _stmt_stack[-1].append(value_83)
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1069_35e641afb9_9
                        value_86 = value_85 + 1.0
                        value_87 = value_86
                        if math.isnan(value_87):
                            value_87 = 0
                        elif math.isinf(value_87):
                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                        else:
                            value_87 = int(value_87)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        if value_88 < 0 or value_88 >= len(value_84.cells):
                            raise PortableFault(1, None)
                        value_89 = value_84.cells[value_88].get()
                        value_90 = value_89 == 88.0
                        value_82 = value_90
                    value_73 = value_82
                if value_73:
                    try:
                        local_t2p_l1072_381d99d455_58 = 16.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_91 = local_t2p_l1069_35e641afb9_9
                        value_92 = value_91 + 2.0
                        local_t2p_l1069_35e641afb9_9 = value_92
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_93 = local_t2p_l1070_222e61ecf2_15
                        value_94 = local_t2p_l1069_35e641afb9_9
                        value_95 = value_93 - value_94
                        value_96 = value_95 > 2.0
                        value_97 = value_96
                        if value_96:
                            value_98 = local_t2p_l1068_9c6f4a6a20_8.get()
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l1069_35e641afb9_9
                            value_101 = value_100
                            if math.isnan(value_101):
                                value_101 = 0
                            elif math.isinf(value_101):
                                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                            else:
                                value_101 = int(value_101)
                            value_102 = int(value_101) & ((1 << 64) - 1)
                            if value_102 < 0 or value_102 >= len(value_99.cells):
                                raise PortableFault(1, None)
                            value_103 = value_99.cells[value_102].get()
                            value_104 = value_103 == 48.0
                            value_97 = value_104
                        value_105 = value_97
                        if value_97:
                            value_106 = local_t2p_l1068_9c6f4a6a20_8.get()
                            _stmt_stack[-1].append(value_106)
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l1069_35e641afb9_9
                            value_109 = value_108 + 1.0
                            value_110 = value_109
                            if math.isnan(value_110):
                                value_110 = 0
                            elif math.isinf(value_110):
                                value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                            else:
                                value_110 = int(value_110)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            if value_111 < 0 or value_111 >= len(value_107.cells):
                                raise PortableFault(1, None)
                            value_112 = value_107.cells[value_111].get()
                            value_113 = value_112 == 111.0
                            value_114 = value_113
                            if not value_113:
                                value_115 = local_t2p_l1068_9c6f4a6a20_8.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l1069_35e641afb9_9
                                value_118 = value_117 + 1.0
                                value_119 = value_118
                                if math.isnan(value_119):
                                    value_119 = 0
                                elif math.isinf(value_119):
                                    value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                else:
                                    value_119 = int(value_119)
                                value_120 = int(value_119) & ((1 << 64) - 1)
                                if value_120 < 0 or value_120 >= len(value_116.cells):
                                    raise PortableFault(1, None)
                                value_121 = value_116.cells[value_120].get()
                                value_122 = value_121 == 79.0
                                value_114 = value_122
                            value_105 = value_114
                        if value_105:
                            try:
                                local_t2p_l1072_381d99d455_58 = 8.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_123 = local_t2p_l1069_35e641afb9_9
                                value_124 = value_123 + 2.0
                                local_t2p_l1069_35e641afb9_9 = value_124
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_125 = local_t2p_l1070_222e61ecf2_15
                                value_126 = local_t2p_l1069_35e641afb9_9
                                value_127 = value_125 - value_126
                                value_128 = value_127 > 2.0
                                value_129 = value_128
                                if value_128:
                                    value_130 = local_t2p_l1068_9c6f4a6a20_8.get()
                                    _stmt_stack[-1].append(value_130)
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l1069_35e641afb9_9
                                    value_133 = value_132
                                    if math.isnan(value_133):
                                        value_133 = 0
                                    elif math.isinf(value_133):
                                        value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                    else:
                                        value_133 = int(value_133)
                                    value_134 = int(value_133) & ((1 << 64) - 1)
                                    if value_134 < 0 or value_134 >= len(value_131.cells):
                                        raise PortableFault(1, None)
                                    value_135 = value_131.cells[value_134].get()
                                    value_136 = value_135 == 48.0
                                    value_129 = value_136
                                value_137 = value_129
                                if value_129:
                                    value_138 = local_t2p_l1068_9c6f4a6a20_8.get()
                                    _stmt_stack[-1].append(value_138)
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_139 = value_138.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = local_t2p_l1069_35e641afb9_9
                                    value_141 = value_140 + 1.0
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_139.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_139.cells[value_143].get()
                                    value_145 = value_144 == 98.0
                                    value_146 = value_145
                                    if not value_145:
                                        value_147 = local_t2p_l1068_9c6f4a6a20_8.get()
                                        _stmt_stack[-1].append(value_147)
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l1069_35e641afb9_9
                                        value_150 = value_149 + 1.0
                                        value_151 = value_150
                                        if math.isnan(value_151):
                                            value_151 = 0
                                        elif math.isinf(value_151):
                                            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                        else:
                                            value_151 = int(value_151)
                                        value_152 = int(value_151) & ((1 << 64) - 1)
                                        if value_152 < 0 or value_152 >= len(value_148.cells):
                                            raise PortableFault(1, None)
                                        value_153 = value_148.cells[value_152].get()
                                        value_154 = value_153 == 66.0
                                        value_146 = value_154
                                    value_137 = value_146
                                if value_137:
                                    try:
                                        local_t2p_l1072_381d99d455_58 = 2.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_155 = local_t2p_l1069_35e641afb9_9
                                        value_156 = value_155 + 2.0
                                        local_t2p_l1069_35e641afb9_9 = value_156
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_157 = local_t2p_l1068_9c6f4a6a20_8.get()
                                        _stmt_stack[-1].append(value_157)
                                        if value_157 is None:
                                            raise PortableFault(1, None)
                                        value_158 = value_157.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l1069_35e641afb9_9
                                        value_160 = value_159
                                        if math.isnan(value_160):
                                            value_160 = 0
                                        elif math.isinf(value_160):
                                            value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                        else:
                                            value_160 = int(value_160)
                                        value_161 = int(value_160) & ((1 << 64) - 1)
                                        if value_161 < 0 or value_161 >= len(value_158.cells):
                                            raise PortableFault(1, None)
                                        value_162 = value_158.cells[value_161].get()
                                        value_163 = value_162 == 43.0
                                        value_164 = value_163
                                        if not value_163:
                                            value_165 = local_t2p_l1068_9c6f4a6a20_8.get()
                                            _stmt_stack[-1].append(value_165)
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165.get()
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = local_t2p_l1069_35e641afb9_9
                                            value_168 = value_167
                                            if math.isnan(value_168):
                                                value_168 = 0
                                            elif math.isinf(value_168):
                                                value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                                            else:
                                                value_168 = int(value_168)
                                            value_169 = int(value_168) & ((1 << 64) - 1)
                                            if value_169 < 0 or value_169 >= len(value_166.cells):
                                                raise PortableFault(1, None)
                                            value_170 = value_166.cells[value_169].get()
                                            value_171 = value_170 == 45.0
                                            value_164 = value_171
                                        if value_164:
                                            def value_172():
                                                nonlocal local_t2p_l1069_35e641afb9_9, local_t2p_l1070_222e61ecf2_15, local_t2p_l1072_381d99d455_58, local_t2p_l1073_d3f4cd62d8_59
                                                try:
                                                    value_173 = local_t2p_l1068_9c6f4a6a20_8.get()
                                                    if value_173 is None:
                                                        raise PortableFault(1, None)
                                                    value_174 = value_173.get()
                                                    value_175 = local_t2p_l1069_35e641afb9_9
                                                    value_176 = value_175
                                                    if math.isnan(value_176):
                                                        value_176 = 0
                                                    elif math.isinf(value_176):
                                                        value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                                                    else:
                                                        value_176 = int(value_176)
                                                    value_177 = int(value_176) & ((1 << 64) - 1)
                                                    if value_177 < 0 or value_177 >= len(value_174.cells):
                                                        raise PortableFault(1, None)
                                                    value_178 = value_174.cells[value_177].get()
                                                    value_179 = value_178 == 45.0
                                                    local_t2p_l1073_d3f4cd62d8_59 = value_179
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_180 = local_t2p_l1069_35e641afb9_9
                                                    value_181 = value_180 + 1.0
                                                    local_t2p_l1069_35e641afb9_9 = value_181
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_182 = local_t2p_l1069_35e641afb9_9
                                                    value_183 = local_t2p_l1070_222e61ecf2_15
                                                    value_184 = value_182 == value_183
                                                    if value_184:
                                                        with _roots.heap.statement_context:
                                                            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_185)
                                                            state._heap.poll()
                                                            _roots.operands[0].append(value_185)
                                                            return (value_185,)
                                                    else:
                                                        pass
                                            _forwarded = value_172()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_186 = _Cell(0.0)
                        value_187 = _Vector([value_186], 1)
                        local_t2p_l1074_a84142884e_187 = _roots.bind(_Cell(value_187))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l1074_a84142884e_187)
                    value_190 = value_189
                local_t2p_l1075_ffeb29e619_190 = _roots.bind(_Cell(value_190))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_192 = local_t2p_l1069_35e641afb9_9
                    local_t2p_l1076_f52cbb6b74_192 = value_192
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_194 = local_t2p_l1076_f52cbb6b74_192
                            value_195 = local_t2p_l1070_222e61ecf2_15
                            value_196 = value_194 < value_195
                            value_197 = value_196
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_197:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l1068_9c6f4a6a20_8.get()
                                _stmt_stack[-1].append(value_198)
                                if value_198 is None:
                                    raise PortableFault(1, None)
                                value_199 = value_198.get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l1076_f52cbb6b74_192
                                value_201 = value_200
                                if math.isnan(value_201):
                                    value_201 = 0
                                elif math.isinf(value_201):
                                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                else:
                                    value_201 = int(value_201)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                if value_202 < 0 or value_202 >= len(value_199.cells):
                                    raise PortableFault(1, None)
                                value_203 = value_199.cells[value_202].get()
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l1072_381d99d455_58
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_de618a50001c.fn_t2p_rt_core_ts_digitValue_370390____e83c267063(state, value_204, value_206)
                                local_t2p_l1077_62f6da52b6_207 = value_207
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_209 = local_t2p_l1077_62f6da52b6_207
                                value_210 = value_209 < 0.0
                                if value_210:
                                    with _roots.heap.statement_context:
                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_211)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_211)
                                        return value_211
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
                                value_212 = local_t2p_l1075_ffeb29e619_190.get()
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = local_t2p_l1072_381d99d455_58
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = local_t2p_l1077_62f6da52b6_207
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_digitsMultiplyAdd_139625__733d82413e(state, value_213, value_215, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l1075_ffeb29e619_190.value = value_218
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_219 = local_t2p_l1076_f52cbb6b74_192
                                value_220 = value_219 + 1.0
                                local_t2p_l1076_f52cbb6b74_192 = value_220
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
                value_221 = local_t2p_l1073_d3f4cd62d8_59
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l1075_ffeb29e619_190.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_73e301235121.fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb(state, value_222, value_224)
                _stmt_stack[-1].append(value_225)
                _roots.operands[0].append(value_225)
                return value_225
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3 = False
def fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3(state, local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3"
    global _linked_fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3 = True
    with state._heap.frame(state, (local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1092_b1d9b8ff39_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 8
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1093_c475a4fb51_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 8
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1092_b1d9b8ff39_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 8:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1093_c475a4fb51_1.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13.tag != 8:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab(state, value_12, value_15)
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
                value_17 = local_t2p_l1092_b1d9b8ff39_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17.tag
                value_19 = value_18 == 8
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1092_b1d9b8ff39_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 8:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1093_c475a4fb51_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e(state, value_22, value_24)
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
                value_26 = local_t2p_l1093_c475a4fb51_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 == 8
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1093_c475a4fb51_1.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 8:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1092_b1d9b8ff39_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintCompareWith_143384__bf69fabf2e(state, value_31, value_33)
                        local_t2p_l1094_94c0690383_34 = value_34
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l1094_94c0690383_34
                        value_37 = value_36 == 0.0
                        if value_37:
                            value_38 = 0.0
                        else:
                            value_39 = local_t2p_l1094_94c0690383_34
                            value_40 = -(value_39)
                            value_38 = value_40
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
            try:
                if 0.0 == 0.0:
                    value_41 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_41 = 0.0 / 0.0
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

_linked_fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba = False
def fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba(state, local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2, local_t2p_l1150_5c304d2740_3):
    "Generated function: fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba"
    global _linked_fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba, unit_51fda80c043a, unit_524762336638, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba = True
    with state._heap.frame(state, (local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2, local_t2p_l1150_5c304d2740_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1148_47a2de92d5_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 == 0.0
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1149_9821e3a5c3_2.get()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1150_5c304d2740_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_12, value_14)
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
                value_16 = local_t2p_l1150_5c304d2740_3.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 == 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1147_0f0441cc3f_0.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1148_47a2de92d5_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_23, value_25)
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
                value_27 = local_t2p_l1147_0f0441cc3f_0.get()
                value_28 = local_t2p_l1149_9821e3a5c3_2.get()
                value_29 = value_27 == value_28
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l1148_47a2de92d5_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_31)
                        local_t2p_l1151_df4acaaa09_32 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1150_5c304d2740_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_35)
                        local_t2p_l1152_98e9b8f484_36 = value_36
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l1151_df4acaaa09_32
                        value_39 = local_t2p_l1152_98e9b8f484_36
                        value_40 = value_38 > value_39
                        if value_40:
                            value_42 = local_t2p_l1151_df4acaaa09_32
                            value_41 = value_42
                        else:
                            value_43 = local_t2p_l1152_98e9b8f484_36
                            value_41 = value_43
                        value_44 = value_41 + 1.0
                        value_45 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.get()
                        value_46 = value_44 > value_45
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                                _stmt_stack[-1].append(value_47)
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
                        value_48 = local_t2p_l1147_0f0441cc3f_0.get()
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1148_47a2de92d5_1.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l1150_5c304d2740_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_49, value_55)
                        _stmt_stack[-1].append(value_56)
                        _roots.operands[0].append(value_56)
                        return value_56
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l1148_47a2de92d5_1.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1150_5c304d2740_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_58, value_60)
                local_t2p_l1153_6cd3bb7472_61 = value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1153_6cd3bb7472_61
                value_64 = value_63 == 0.0
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf(state)
                        _stmt_stack[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l1153_6cd3bb7472_61
                value_67 = value_66 > 0.0
                if value_67:
                    value_69 = local_t2p_l1147_0f0441cc3f_0.get()
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l1148_47a2de92d5_1.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l1150_5c304d2740_3.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_72, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_70, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_68 = value_77
                else:
                    value_78 = local_t2p_l1149_9821e3a5c3_2.get()
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1150_5c304d2740_3.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l1148_47a2de92d5_1.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_81, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_79, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_68 = value_86
                _roots.operands[0].append(value_68)
                return value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_num_161826____d0c41c2ff5 = False
def fn_t2p_rt_core_ts_num_161826____d0c41c2ff5(state, local_t2p_l1262_54f2257155_0):
    "Generated function: fn_t2p_rt_core_ts_num_161826____d0c41c2ff5"
    global _linked_fn_t2p_rt_core_ts_num_161826____d0c41c2ff5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_num_161826____d0c41c2ff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_num_161826____d0c41c2ff5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1262_54f2257155_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1262_54f2257155_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338 = False
def fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338(state, local_t2p_l1319_8e6c12d567_0, local_t2p_l1320_0e63055124_1):
    "Generated function: fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338"
    global _linked_fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338 = True
    with state._heap.frame(state, (local_t2p_l1319_8e6c12d567_0, local_t2p_l1320_0e63055124_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1319_8e6c12d567_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("indexOf")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1321_25514f801d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1321_25514f801d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1320_0e63055124_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_162391____e2778af36f(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1322_756a391089_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1322_756a391089_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1320_0e63055124_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1321_25514f801d_6
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_19, value_20, value_26)
                local_t2p_l1323_d093f98300_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1321_25514f801d_6
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1322_756a391089_11
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1323_d093f98300_27
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_30, value_32, value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a = False
def fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a(state, local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1):
    "Generated function: fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a"
    global _linked_fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a = True
    with state._heap.frame(state, (local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1330_c9453930cf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("includes")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1332_d3a753b02b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1332_d3a753b02b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1331_4485f46601_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("includes")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933(state, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1331_4485f46601_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_162391____e2778af36f(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1333_9295fcca58_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1331_4485f46601_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_24)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1332_d3a753b02b_6
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_26, value_27, value_33)
                local_t2p_l1334_c303ee934b_34 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1332_d3a753b02b_6
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1333_9295fcca58_18
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1334_c303ee934b_34
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_37, value_39, value_41)
                value_43 = value_42 >= 0.0
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380 = False
def fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380(state, local_t2p_l1698_874b103f2b_0, local_t2p_l1699_9ba02651eb_1):
    "Generated function: fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380"
    global _linked_fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayMap_198788____19bb3aa380 = True
    with state._heap.frame(state, (local_t2p_l1698_874b103f2b_0, local_t2p_l1699_9ba02651eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1698_874b103f2b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1700_2c73da1af7_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1699_9ba02651eb_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1701_d334225e2d_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1701_d334225e2d_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1699_9ba02651eb_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1702_81478edeba_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1698_874b103f2b_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1700_2c73da1af7_5
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1703_c1481a5fc4_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1704_1b585e45bc_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l1704_1b585e45bc_25
                            value_28 = local_t2p_l1700_2c73da1af7_5
                            value_29 = value_27 < value_28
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_31 = local_t2p_l1704_1b585e45bc_25
                                            local_t2p_l1705_ce9486d568_31 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_33 = local_t2p_l1705_ce9486d568_31
                                        value_34 = value_33 == 0.0
                                        if value_34:
                                            value_35 = "0"
                                        else:
                                            value_36 = local_t2p_l1705_ce9486d568_31
                                            value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                            value_35 = value_37
                                        value_38 = _roots.keep(value_35)
                                    value_39 = "" + value_38
                                    value_40 = value_39
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    state._heap.poll()
                                    local_t2p_l1706_072e590982_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l1698_874b103f2b_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1706_072e590982_41.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_44, value_46)
                                    if value_47:
                                        def value_48():
                                            nonlocal local_t2p_l1700_2c73da1af7_5, local_t2p_l1704_1b585e45bc_25
                                            with _roots.heap.statement_context:
                                                value_49 = local_t2p_l1703_c1481a5fc4_24.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l1706_072e590982_41.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = local_t2p_l1701_d334225e2d_10.get()
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = local_t2p_l1702_81478edeba_18.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_57 = local_t2p_l1698_874b103f2b_0.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = local_t2p_l1706_072e590982_41.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l1704_1b585e45bc_25
                                                        value_64 = value_63
                                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                                                        _stmt_stack[-1].append(value_65)
                                                        state._heap.poll()
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l1698_874b103f2b_0.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _roots.keep(_Vector([value_62, value_66, value_68], 3))
                                                        local_t2p_l1707_3c87365ab9_69 = _roots.bind(_Cell(value_69))
                                                    value_71 = _roots.keep(local_t2p_l1707_3c87365ab9_69)
                                                    value_72 = value_71
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_54, value_56, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_50, value_52, value_75)
                                        value_48()
                                    else:
                                        def value_77():
                                            nonlocal local_t2p_l1700_2c73da1af7_5, local_t2p_l1704_1b585e45bc_25
                                            _stmt_stack.append([])
                                            try:
                                                value_78 = local_t2p_l1703_c1481a5fc4_24.get()
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3(state, value_79)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_77()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_81 = local_t2p_l1704_1b585e45bc_25
                                value_82 = value_81 + 1.0
                                local_t2p_l1704_1b585e45bc_25 = value_82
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
                value_83 = local_t2p_l1703_c1481a5fc4_24.get()
                _roots.operands[0].append(value_83)
                return value_83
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

_linked_fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108 = False
def fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108(state, local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108"
    global _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108 = True
    with state._heap.frame(state, (local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1806_b3808705ac_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1808_8d3b704df6_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1807_3763327257_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1809_c7c1522d57_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1809_c7c1522d57_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1809_c7c1522d57_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_15 = local_t2p_l1808_8d3b704df6_5
                    value_16 = value_15 - 1.0
                    local_t2p_l1810_149d83d473_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l1810_149d83d473_16
                            value_19 = value_18 >= 0.0
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l1809_c7c1522d57_10
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l1807_3763327257_1.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(1.0)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_28 = local_t2p_l1806_b3808705ac_0.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l1810_149d83d473_16
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_29, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l1810_149d83d473_16
                                        value_35 = value_34
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                                        _stmt_stack[-1].append(value_36)
                                        state._heap.poll()
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l1806_b3808705ac_0.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _roots.keep(_Vector([value_33, value_37, value_39], 3))
                                        local_t2p_l1811_fc8bc43709_40 = _roots.bind(_Cell(value_40))
                                    value_42 = _roots.keep(local_t2p_l1811_fc8bc43709_40)
                                    value_43 = value_42
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_22, value_27, value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                                if value_47:
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l1810_149d83d473_16
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_50)
                                        return value_50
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
                                value_51 = local_t2p_l1810_149d83d473_16
                                value_52 = value_51 - 1.0
                                local_t2p_l1810_149d83d473_16 = value_52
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
                value_53 = -(1.0)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                state._heap.poll()
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126 = False
def fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126(state, local_t2p_l1812_08ddfd15f3_0, local_t2p_l1813_869e7240c7_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126"
    global _linked_fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126 = True
    with state._heap.frame(state, (local_t2p_l1812_08ddfd15f3_0, local_t2p_l1813_869e7240c7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1812_08ddfd15f3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1814_a6b4e07565_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1814_a6b4e07565_5
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = False
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        state._heap.poll()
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
                value_11 = local_t2p_l1813_869e7240c7_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1815_54b1aa7ace_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1813_869e7240c7_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1814_a6b4e07565_5
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(0.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_20, value_22, value_23)
                local_t2p_l1816_4de8ee08d1_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_26 = local_t2p_l1816_4de8ee08d1_24
                    local_t2p_l1817_f1d8fe27b6_26 = value_26
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l1817_f1d8fe27b6_26
                            value_29 = local_t2p_l1814_a6b4e07565_5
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
                                value_32 = local_t2p_l1812_08ddfd15f3_0.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l1817_f1d8fe27b6_26
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l1815_54b1aa7ace_14
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSameValueZero_137463____970573a0e9(state, value_37, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = True
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_42)
                                        return value_42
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
                                value_43 = local_t2p_l1817_f1d8fe27b6_26
                                value_44 = value_43 + 1.0
                                local_t2p_l1817_f1d8fe27b6_26 = value_44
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
                value_45 = False
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                _stmt_stack[-1].append(value_46)
                state._heap.poll()
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0 = False
def fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0(state, local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1):
    "Generated function: fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0"
    global _linked_fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0, unit_232313f05355, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0 = True
    with state._heap.frame(state, (local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_4)
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2118_3a811a72ad_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = value_8.tag
                    value_10 = value_9 != 7
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Bind must be called on a function")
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l2120_0c71126b93_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2120_0c71126b93_13)
                    value_16 = value_15
                local_t2p_l2121_c76f1d3870_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2121_c76f1d3870_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2122_6c96736bc2_17 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l2122_6c96736bc2_17
                            value_20 = local_t2p_l2119_d25c22f72e_1.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2121_c76f1d3870_16
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l2119_d25c22f72e_1.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l2122_6c96736bc2_17
                                value_32 = value_31
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = value_28.capacity
                                try:
                                    value_28.cells.append(_Cell(value_34))
                                    value_36 = len(value_28.cells)
                                    value_28.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                                    if value_28.capacity != value_35:
                                        value_28.owner = object()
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
                                value_37 = local_t2p_l2122_6c96736bc2_17
                                value_38 = value_37 + 1.0
                                local_t2p_l2122_6c96736bc2_17 = value_38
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
                value_39 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_39)
                if value_39.tag != 7:
                    raise PortableFault(1, None)
                value_40 = value_39._read(0)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2119_d25c22f72e_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2121_c76f1d3870_16
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(6, [value_45, value_50, value_52])
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_43, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l2123_8a9aa65f75_55 = value_55
                _roots.scopes[-1].append(local_t2p_l2123_8a9aa65f75_55)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2124_0126ad29f4_56 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("length")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_59, value_60)
                if value_61:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l2118_3a811a72ad_0.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("length")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            local_t2p_l2125_8e365ce96a_65 = value_65
                            _roots.scopes[-1].append(local_t2p_l2125_8e365ce96a_65)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l2125_8e365ce96a_65
                            value_68 = value_67.tag
                            value_69 = value_68 == 3
                            if value_69:
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l2125_8e365ce96a_65
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_71)
                                    local_t2p_l2126_883c1cfee5_72 = value_72
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_74 = local_t2p_l2126_883c1cfee5_72
                                    value_75 = local_t2p_l2121_c76f1d3870_16
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = len(value_76.cells)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    value_79 = float(value_78)
                                    value_80 = value_74 - value_79
                                    local_t2p_l2124_0126ad29f4_56 = value_80
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l2124_0126ad29f4_56
                                    value_82 = value_81 < 0.0
                                    if value_82:
                                        def value_83():
                                            nonlocal local_t2p_l2124_0126ad29f4_56, local_t2p_l2126_883c1cfee5_72
                                            try:
                                                local_t2p_l2124_0126ad29f4_56 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_83()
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
                value_84 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("name")
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                local_t2p_l2127_9e69c2e225_87 = value_87
                _roots.scopes[-1].append(local_t2p_l2127_9e69c2e225_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l2123_8a9aa65f75_55
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l2127_9e69c2e225_87
                value_92 = value_91.tag
                value_93 = value_92 == 4
                if value_93:
                    value_95 = local_t2p_l2127_9e69c2e225_87
                    if value_95.tag != 4:
                        raise PortableFault(1, None)
                    value_96 = value_95._read(0)
                    value_94 = value_96
                else:
                    value_94 = ""
                value_97 = "bound " + value_94
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l2124_0126ad29f4_56
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_90, value_98, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l2123_8a9aa65f75_55
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_103)
                _stmt_stack[-1].append(value_104)
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204 = False
def fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204(state, local_t2p_l2145_586903718d_0, local_t2p_l2146_336636d9f4_1):
    "Generated function: fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204"
    global _linked_fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectConstruct_236246___ef310fb204 = True
    with state._heap.frame(state, (local_t2p_l2145_586903718d_0, local_t2p_l2146_336636d9f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2146_336636d9f4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2147_f4b405b5bc_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2147_f4b405b5bc_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2147_f4b405b5bc_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2147_f4b405b5bc_6
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2146_336636d9f4_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 < 3.0
                if value_19:
                    value_21 = local_t2p_l2147_f4b405b5bc_6
                    value_20 = value_21
                else:
                    value_22 = local_t2p_l2146_336636d9f4_1.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(2.0)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_20 = value_25
                local_t2p_l2148_b0c31e9121_25 = value_20
                _roots.scopes[-1].append(local_t2p_l2148_b0c31e9121_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2146_336636d9f4_1.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 >= 3.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l2148_b0c31e9121_25
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff(state, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l2146_336636d9f4_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("Reflect.construct")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l2149_7e8e6a5ec7_42 = value_42
                _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l2147_f4b405b5bc_6
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2149_7e8e6a5ec7_42
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2148_b0c31e9121_25
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d(state, value_45, value_47, value_49)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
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

_linked_fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805 = False
def fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805(state, local_t2p_l2309_38f76ef0db_0, local_t2p_l2310_c8dde78b63_1, local_t2p_l2311_e24e86dba7_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805"
    global _linked_fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805 = True
    with state._heap.frame(state, (local_t2p_l2309_38f76ef0db_0, local_t2p_l2310_c8dde78b63_1, local_t2p_l2311_e24e86dba7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2309_38f76ef0db_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2310_c8dde78b63_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2311_e24e86dba7_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac(state, value_5, value_7, value_9, value_10)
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

_linked_fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd = False
def fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("__proto__")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get __proto__")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("set __proto__")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d = False
def fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("bind")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("bind")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0, invoke, clone, state._function_code(fn_t2p_rt_core_ts_functionBind_232451____fffb5481c0), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850 = False
def fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271518____c8b8313850 = True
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
                value_3 = _Cell("forEach")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayForEach_202575____8164711ce4), (state, ))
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

_linked_fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43 = False
def fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43(state, local_t2p_l2469_0abe71dbcf_0, local_t2p_l2470_7d04291b05_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43 = True
    with state._heap.frame(state, (local_t2p_l2469_0abe71dbcf_0, local_t2p_l2470_7d04291b05_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2469_0abe71dbcf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Array")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_builtinNext_277215____beb146845e(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03 = False
def fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03(state, local_t2p_l2692_e1e290e3f5_0, local_t2p_l2693_d067ca8720_1):
    "Generated function: fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03"
    global _linked_fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapKeys_307648____1bd94ddd03 = True
    with state._heap.frame(state, (local_t2p_l2692_e1e290e3f5_0, local_t2p_l2693_d067ca8720_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2692_e1e290e3f5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("keys")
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
                value_7 = local_t2p_l2692_e1e290e3f5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("map-keys")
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

_linked_fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373 = False
def fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373(state, local_t2p_l2760_3893f0115c_0, local_t2p_l2761_29827b4a27_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373"
    global _linked_fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373 = True
    with state._heap.frame(state, (local_t2p_l2760_3893f0115c_0, local_t2p_l2761_29827b4a27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2760_3893f0115c_0.get()
                local_t2p_l2762_59a0f9d829_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l2762_59a0f9d829_3.get()
                        value_6 = value_5.tag
                        value_7 = value_6 == 7
                        value_8 = value_7
                        if not value_7:
                            value_9 = local_t2p_l2762_59a0f9d829_3.get()
                            value_10 = value_9.tag
                            value_11 = value_10 == 4
                            value_8 = value_11
                        value_12 = value_8
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_12:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l2762_59a0f9d829_3.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l2761_29827b4a27_1.get()
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_14, value_16)
                            if value_17:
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
                            value_18 = local_t2p_l2762_59a0f9d829_3.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l2762_59a0f9d829_3.value = value_20
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7 = False
def fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7(state, local_t2p_l2901_d47f5c823d_0, local_t2p_l2902_bd0ea40e7b_1):
    "Generated function: fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7"
    global _linked_fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a3f5c78ce292, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7 = True
    with state._heap.frame(state, (local_t2p_l2901_d47f5c823d_0, local_t2p_l2902_bd0ea40e7b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2902_bd0ea40e7b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2903_7675bd90fe_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2903_7675bd90fe_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = _Vector([], 0)
                        local_t2p_l2904_3277d39b56_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2904_3277d39b56_9)
                    value_12 = value_11
                local_t2p_l2905_f27de97a05_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2906_b77548101b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l2906_b77548101b_14)
                    value_17 = value_16
                local_t2p_l2907_8fb35d0450_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2908_4886336e0d_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l2908_4886336e0d_18
                            value_21 = local_t2p_l2903_7675bd90fe_7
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
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l2903_7675bd90fe_7
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    value_30 = local_t2p_l2908_4886336e0d_18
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
                                    local_t2p_l2909_b7755bb608_33 = _roots.bind(_Cell(value_33))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l2902_bd0ea40e7b_1.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l2909_b7755bb608_33.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(True)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_36, value_38, value_39)
                                    if value_40:
                                        def value_41():
                                            nonlocal local_t2p_l2908_4886336e0d_18
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l2907_8fb35d0450_17.get()
                                                _stmt_stack[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = local_t2p_l2902_bd0ea40e7b_1.get()
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = local_t2p_l2909_b7755bb608_33.get()
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad(state, value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = value_43.capacity
                                                try:
                                                    value_43.cells.append(_Cell(value_50))
                                                    value_52 = len(value_43.cells)
                                                    value_43.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                                    if value_43.capacity != value_51:
                                                        value_43.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_53 = local_t2p_l2905_f27de97a05_12.get()
                                                _stmt_stack[-1].append(value_53)
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = local_t2p_l2909_b7755bb608_33.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = value_54.capacity
                                                try:
                                                    value_54.cells.append(_Cell(value_55))
                                                    value_57 = len(value_54.cells)
                                                    value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                    if value_54.capacity != value_56:
                                                        value_54.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_41()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l2908_4886336e0d_18
                                value_59 = value_58 + 1.0
                                local_t2p_l2908_4886336e0d_18 = value_59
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
                try:
                    local_t2p_l2910_a4bd44e68c_59 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_61 = local_t2p_l2910_a4bd44e68c_59
                            value_62 = local_t2p_l2905_f27de97a05_12.get()
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = len(value_63.cells)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            value_66 = float(value_65)
                            value_67 = value_61 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l2901_d47f5c823d_0.get()
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l2905_f27de97a05_12.get()
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l2910_a4bd44e68c_59
                                value_74 = value_73
                                if math.isnan(value_74):
                                    value_74 = 0
                                elif math.isinf(value_74):
                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                else:
                                    value_74 = int(value_74)
                                value_75 = int(value_74) & ((1 << 64) - 1)
                                if value_75 < 0 or value_75 >= len(value_72.cells):
                                    raise PortableFault(1, None)
                                value_76 = value_72.cells[value_75].get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l2907_8fb35d0450_17.get()
                                _stmt_stack[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l2910_a4bd44e68c_59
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
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9(state, value_70, value_77, value_84)
                                _stmt_stack[-1].append(value_85)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_86 = local_t2p_l2910_a4bd44e68c_59
                                value_87 = value_86 + 1.0
                                local_t2p_l2910_a4bd44e68c_59 = value_87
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
                value_88 = local_t2p_l2901_d47f5c823d_0.get()
                _roots.operands[0].append(value_88)
                return value_88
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

_linked_fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311 = False
def fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311(state, local_t2p_l3102_e6b468c85a_0, local_t2p_l3103_a6426f0e42_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311"
    global _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_354942___9b4ffcc311 = True
    with state._heap.frame(state, (local_t2p_l3102_e6b468c85a_0, local_t2p_l3103_a6426f0e42_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3102_e6b468c85a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3103_a6426f0e42_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a(state, value_4, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3103_a6426f0e42_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToPropertyKey_356164____e34654983f(state, value_10)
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

_linked_fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb = False
def fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb"
    global _linked_fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Array")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3167_bb8f56a009_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3167_bb8f56a009_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3167_bb8f56a009_12
                            value_15 = value_14.tag
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3167_bb8f56a009_12
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("isArray")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l3167_bb8f56a009_12
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("from")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l3167_bb8f56a009_12
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_35, value_36, value_40, value_41, value_42, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_45 = local_t2p_l3167_bb8f56a009_12
                            value_46 = value_45.tag
                            value_47 = value_46 == 7
                            if value_47:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l3167_bb8f56a009_12
                                    if value_48.tag != 7:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("Array")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_50, value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_53 = local_t2p_l3167_bb8f56a009_12
                            state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b.value = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l3167_bb8f56a009_12
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f(state, value_55)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_57 = state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b.get()
                _roots.operands[0].append(value_57)
                return value_57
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

_linked_fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785 = False
def fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785(state, local_t2p_l3254_959eb5e5ea_0, local_t2p_l3255_b5ae313434_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785"
    global _linked_fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785, unit_73e301235121, unit_a3f5c78ce292, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsParseInt_373398____d8edbc4785 = True
    with state._heap.frame(state, (local_t2p_l3254_959eb5e5ea_0, local_t2p_l3255_b5ae313434_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l3254_959eb5e5ea_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l3256_7af833cd4c_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l3256_7af833cd4c_6)
                    value_9 = value_8
                local_t2p_l3257_9ebeba6641_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3257_9ebeba6641_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3258_b260416300_10 = 0.0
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
                        value_12 = local_t2p_l3258_b260416300_10
                        value_13 = local_t2p_l3257_9ebeba6641_9
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = len(value_14.cells)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = float(value_16)
                        value_18 = value_12 < value_17
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l3257_9ebeba6641_9
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l3258_b260416300_10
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
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_26)
                            value_19 = value_27
                        value_28 = value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_28:
                        break
                    try:
                        try:
                            value_29 = local_t2p_l3258_b260416300_10
                            value_30 = value_29 + 1.0
                            local_t2p_l3258_b260416300_10 = value_30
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
                local_t2p_l3259_144c9f9242_30 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l3258_b260416300_10
                value_33 = local_t2p_l3257_9ebeba6641_9
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_32 < value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l3257_9ebeba6641_9
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3258_b260416300_10
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44].get()
                    value_46 = value_45 == 43.0
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l3257_9ebeba6641_9
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l3258_b260416300_10
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        if value_52 < 0 or value_52 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_53 = value_49.cells[value_52].get()
                        value_54 = value_53 == 45.0
                        value_47 = value_54
                    value_39 = value_47
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l3257_9ebeba6641_9
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l3258_b260416300_10
                        value_58 = value_57
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_56.cells):
                            raise PortableFault(1, None)
                        value_60 = value_56.cells[value_59].get()
                        value_61 = value_60 == 45.0
                        if value_61:
                            try:
                                value_62 = -(1.0)
                                local_t2p_l3259_144c9f9242_30 = value_62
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
                        value_63 = local_t2p_l3258_b260416300_10
                        value_64 = value_63 + 1.0
                        local_t2p_l3258_b260416300_10 = value_64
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
                value_65 = local_t2p_l3255_b5ae313434_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc(state, value_66)
                local_t2p_l3260_453502d88b_67 = value_67
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3261_f34926ec41_68 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l3260_453502d88b_67
                value_71 = value_70 != 0.0
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l3260_453502d88b_67
                        value_73 = value_72 < 2.0
                        value_74 = value_73
                        if not value_73:
                            value_75 = local_t2p_l3260_453502d88b_67
                            value_76 = value_75 > 36.0
                            value_74 = value_76
                        if value_74:
                            try:
                                if 0.0 == 0.0:
                                    value_77 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_77 = 0.0 / 0.0
                                return value_77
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
                        value_78 = local_t2p_l3260_453502d88b_67
                        value_79 = value_78 != 16.0
                        if value_79:
                            try:
                                local_t2p_l3261_f34926ec41_68 = False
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
                    try:
                        local_t2p_l3260_453502d88b_67 = 10.0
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
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l3261_f34926ec41_68
                value_81 = value_80
                if value_80:
                    value_82 = local_t2p_l3258_b260416300_10
                    value_83 = value_82 + 1.0
                    value_84 = local_t2p_l3257_9ebeba6641_9
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    _stmt_stack[-1].append(value_85)
                    value_86 = len(value_85.cells)
                    value_87 = int(value_86) & ((1 << 64) - 1)
                    value_88 = float(value_87)
                    value_89 = value_83 < value_88
                    value_81 = value_89
                value_90 = value_81
                if value_81:
                    value_91 = local_t2p_l3257_9ebeba6641_9
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l3258_b260416300_10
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
                    value_97 = value_96 == 48.0
                    value_90 = value_97
                value_98 = value_90
                if value_90:
                    value_99 = local_t2p_l3257_9ebeba6641_9
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99.get()
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l3258_b260416300_10
                    value_102 = value_101 + 1.0
                    value_103 = value_102
                    if math.isnan(value_103):
                        value_103 = 0
                    elif math.isinf(value_103):
                        value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                    else:
                        value_103 = int(value_103)
                    value_104 = int(value_103) & ((1 << 64) - 1)
                    if value_104 < 0 or value_104 >= len(value_100.cells):
                        raise PortableFault(1, None)
                    value_105 = value_100.cells[value_104].get()
                    value_106 = value_105 == 120.0
                    value_107 = value_106
                    if not value_106:
                        value_108 = local_t2p_l3257_9ebeba6641_9
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l3258_b260416300_10
                        value_111 = value_110 + 1.0
                        value_112 = value_111
                        if math.isnan(value_112):
                            value_112 = 0
                        elif math.isinf(value_112):
                            value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                        else:
                            value_112 = int(value_112)
                        value_113 = int(value_112) & ((1 << 64) - 1)
                        if value_113 < 0 or value_113 >= len(value_109.cells):
                            raise PortableFault(1, None)
                        value_114 = value_109.cells[value_113].get()
                        value_115 = value_114 == 88.0
                        value_107 = value_115
                    value_98 = value_107
                if value_98:
                    try:
                        value_116 = local_t2p_l3258_b260416300_10
                        value_117 = value_116 + 2.0
                        local_t2p_l3258_b260416300_10 = value_117
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l3260_453502d88b_67 = 16.0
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
                value_118 = local_t2p_l3258_b260416300_10
                local_t2p_l3262_f0e64142cb_118 = value_118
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
                        value_120 = local_t2p_l3258_b260416300_10
                        value_121 = local_t2p_l3257_9ebeba6641_9
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = len(value_122.cells)
                        value_124 = int(value_123) & ((1 << 64) - 1)
                        value_125 = float(value_124)
                        value_126 = value_120 < value_125
                        value_127 = value_126
                        if value_126:
                            value_128 = local_t2p_l3257_9ebeba6641_9
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l3258_b260416300_10
                            value_131 = value_130
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            if value_132 < 0 or value_132 >= len(value_129.cells):
                                raise PortableFault(1, None)
                            value_133 = value_129.cells[value_132].get()
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l3260_453502d88b_67
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_de618a50001c.fn_t2p_rt_core_ts_digitValue_370390____e83c267063(state, value_134, value_136)
                            value_138 = value_137 >= 0.0
                            value_127 = value_138
                        value_139 = value_127
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_139:
                        break
                    try:
                        try:
                            value_140 = local_t2p_l3258_b260416300_10
                            value_141 = value_140 + 1.0
                            local_t2p_l3258_b260416300_10 = value_141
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
                value_142 = local_t2p_l3258_b260416300_10
                value_143 = local_t2p_l3262_f0e64142cb_118
                value_144 = value_142 == value_143
                if value_144:
                    try:
                        if 0.0 == 0.0:
                            value_145 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_145 = 0.0 / 0.0
                        return value_145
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
                value_146 = local_t2p_l3260_453502d88b_67
                value_147 = value_146 == 10.0
                if value_147:
                    value_149 = local_t2p_l3257_9ebeba6641_9
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149.get()
                    _stmt_stack[-1].append(value_150)
                    value_151 = local_t2p_l3262_f0e64142cb_118
                    value_152 = value_151
                    if math.isnan(value_152):
                        value_152 = 0
                    elif math.isinf(value_152):
                        value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                    else:
                        value_152 = int(value_152)
                    value_153 = int(value_152) & ((1 << 64) - 1)
                    value_154 = local_t2p_l3258_b260416300_10
                    value_155 = value_154
                    if math.isnan(value_155):
                        value_155 = 0
                    elif math.isinf(value_155):
                        value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                    else:
                        value_155 = int(value_155)
                    value_156 = int(value_155) & ((1 << 64) - 1)
                    if value_153 < 0 or value_156 < value_153 or value_156 > len(value_150.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_157 = _roots.keep(bytearray())
                    for value_158 in range(value_153, value_156):
                        value_159 = _roots.keep(value_150.cells[value_158].get())
                        if not (0 <= value_159 <= 65535) or int(value_159) != value_159:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_160 = int(value_159)
                        value_157.append(value_160 & 255)
                        value_157.append(value_160 >> 8)
                    try:
                        value_161 = value_157.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    if not _t2p_decimal_literal(value_161):
                        raise PortableFault(1, "t2p: internal: not a decimal literal")
                    value_162 = float(value_161)
                    value_148 = value_162
                else:
                    value_163 = local_t2p_l3257_9ebeba6641_9
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = local_t2p_l3262_f0e64142cb_118
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = local_t2p_l3258_b260416300_10
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l3260_453502d88b_67
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f(state, value_164, value_166, value_168, value_170)
                    value_148 = value_171
                local_t2p_l3263_280108fc7f_171 = value_148
            except (_Return, _Thrown) as _stmt_error:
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
                value_173 = local_t2p_l3259_144c9f9242_30
                value_174 = local_t2p_l3263_280108fc7f_171
                value_175 = value_173 * value_174
                return value_175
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

_linked_fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd = False
def fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd(state, local_t2p_l3278_16953aae1f_0, local_t2p_l3279_c11c739f4f_1):
    "Generated function: fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd"
    global _linked_fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd = True
    with state._heap.frame(state, (local_t2p_l3278_16953aae1f_0, local_t2p_l3279_c11c739f4f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3279_c11c739f4f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ceilNumber_374909____7e5ddde9d9(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_lnTwo_379416____c4537927de = False
def fn_t2p_rt_core_ts_lnTwo_379416____c4537927de(state):
    "Generated function: fn_t2p_rt_core_ts_lnTwo_379416____c4537927de"
    global _linked_fn_t2p_rt_core_ts_lnTwo_379416____c4537927de, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_lnTwo_379416____c4537927de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_lnTwo_379416____c4537927de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_378423____0e3bacee86(0.6931471805599453, 2.3190468138462996e-17)
                        local_t2p_l3338_42aff3d467_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l3338_42aff3d467_1)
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

_linked_fn_t2p_rt_core_ts_mathLog_383124____442fc29152 = False
def fn_t2p_rt_core_ts_mathLog_383124____442fc29152(state, local_t2p_l3383_f5da89935e_0, local_t2p_l3384_6e52bfec22_1):
    "Generated function: fn_t2p_rt_core_ts_mathLog_383124____442fc29152"
    global _linked_fn_t2p_rt_core_ts_mathLog_383124____442fc29152, unit_3d0c4d3b503e, unit_73e301235121, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathLog_383124____442fc29152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathLog_383124____442fc29152 = True
    with state._heap.frame(state, (local_t2p_l3383_f5da89935e_0, local_t2p_l3384_6e52bfec22_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3384_6e52bfec22_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_7)
                local_t2p_l3385_0b80a254b6_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3385_0b80a254b6_8
                value_11 = value_10 == 0.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = -(1.0)
                        if 0.0 == 0.0:
                            value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = value_12 / 0.0
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        state._heap.poll()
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
                value_16 = local_t2p_l3385_0b80a254b6_8
                value_17 = value_16 < 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_18 = 0.0 / 0.0
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        state._heap.poll()
                        _roots.operands[0].append(value_20)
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
                value_21 = local_t2p_l3385_0b80a254b6_8
                value_22 = local_t2p_l3385_0b80a254b6_8
                value_23 = value_21 != value_22
                value_24 = value_23
                if not value_23:
                    value_25 = local_t2p_l3385_0b80a254b6_8
                    if 0.0 == 0.0:
                        value_26 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_26 = 1.0 / 0.0
                    value_27 = value_25 == value_26
                    value_24 = value_27
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l3385_0b80a254b6_8
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        state._heap.poll()
                        _roots.operands[0].append(value_30)
                        return value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l3385_0b80a254b6_8
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1(state, value_32)
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2 = False
def fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2(state):
    "Generated function: fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2"
    global _linked_fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsMathGlobal_383493____c3513f86c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l3388_65cb7297a8_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l3388_65cb7297a8_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l3388_65cb7297a8_4
                            value_7 = value_6.tag
                            value_8 = value_7 == 7
                            if value_8:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l3388_65cb7297a8_4
                                    if value_9.tag != 7:
                                        raise PortableFault(1, None)
                                    value_10 = value_9._read(0)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell("floor")
                                    _stmt_stack[-1].append(value_12)
                                    def value_13():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_13()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85), (state, ))
                                    value_14 = _roots.keep(value_13())
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_11, value_12, value_15)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3388_65cb7297a8_4
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("ceil")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mathCeil_375598____6879e690fd), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l3388_65cb7297a8_4
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("round")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mathRound_375729____54f8a15785(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mathRound_375729____54f8a15785, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mathRound_375729____54f8a15785), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l3388_65cb7297a8_4
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("trunc")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l3388_65cb7297a8_4
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("abs")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_mathAbs_375995____3f75ca3d69), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l3388_65cb7297a8_4
                                    if value_49.tag != 7:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("sign")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_mathSign_376228____fc8467d368(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mathSign_376228____fc8467d368, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mathSign_376228____fc8467d368), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l3388_65cb7297a8_4
                                    if value_57.tag != 7:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("clz32")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l3388_65cb7297a8_4
                                    if value_65.tag != 7:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("imul")
                                    _stmt_stack[-1].append(value_68)
                                    def value_69():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_69()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8), (state, ))
                                    value_70 = _roots.keep(value_69())
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_67, value_68, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l3388_65cb7297a8_4
                                    if value_73.tag != 7:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("max")
                                    _stmt_stack[-1].append(value_76)
                                    def value_77():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_77()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_mathMax_377512____79622c9cfe), (state, ))
                                    value_78 = _roots.keep(value_77())
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_75, value_76, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l3388_65cb7297a8_4
                                    if value_81.tag != 7:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("min")
                                    _stmt_stack[-1].append(value_84)
                                    def value_85():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_85()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a), (state, ))
                                    value_86 = _roots.keep(value_85())
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_83, value_84, value_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l3388_65cb7297a8_4
                                    if value_89.tag != 7:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._read(0)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("sqrt")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("sqrt")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_94)
                                    def value_95():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_95()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852), (state, ))
                                    value_96 = _roots.keep(value_95())
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_93, value_94, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(False)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(True)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(True)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_91, value_92, value_99, value_100, value_101, value_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l3388_65cb7297a8_4
                                    if value_104.tag != 7:
                                        raise PortableFault(1, None)
                                    value_105 = value_104._read(0)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("pow")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("pow")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_109)
                                    def value_110():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathPow_382940____7613130750(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_110()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathPow_382940____7613130750, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathPow_382940____7613130750), (state, ))
                                    value_111 = _roots.keep(value_110())
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_108, value_109, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(True)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_106, value_107, value_114, value_115, value_116, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l3388_65cb7297a8_4
                                    if value_119.tag != 7:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(0)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("log")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("log")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_124)
                                    def value_125():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_mathLog_383124____442fc29152(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_125()
                                        return _Function(fn_t2p_rt_core_ts_mathLog_383124____442fc29152, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mathLog_383124____442fc29152), (state, ))
                                    value_126 = _roots.keep(value_125())
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_123, value_124, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(False)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(True)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_121, value_122, value_129, value_130, value_131, value_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l3388_65cb7297a8_4
                                    if value_134.tag != 7:
                                        raise PortableFault(1, None)
                                    value_135 = value_134._read(0)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("random")
                                    _stmt_stack[-1].append(value_137)
                                    def value_138():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_138()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18), (state, ))
                                    value_139 = _roots.keep(value_138())
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_136, value_137, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l3388_65cb7297a8_4
                                    if value_142.tag != 7:
                                        raise PortableFault(1, None)
                                    value_143 = value_142._read(0)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("PI")
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = 3.141592653589793
                                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(False)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(False)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_144, value_145, value_148, value_149, value_150, value_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l3388_65cb7297a8_4
                                    if value_153.tag != 7:
                                        raise PortableFault(1, None)
                                    value_154 = value_153._read(0)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell("E")
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = 2.718281828459045
                                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_157,))
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(False)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(False)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(False)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_155, value_156, value_159, value_160, value_161, value_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_164 = local_t2p_l3388_65cb7297a8_4
                                    if value_164.tag != 7:
                                        raise PortableFault(1, None)
                                    value_165 = value_164._read(0)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("LN10")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = 2.302585092994046
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(False)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(False)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(False)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_166, value_167, value_170, value_171, value_172, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l3388_65cb7297a8_4
                                    if value_175.tag != 7:
                                        raise PortableFault(1, None)
                                    value_176 = value_175._read(0)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("LN2")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = 0.6931471805599453
                                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(False)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(False)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(False)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_177, value_178, value_181, value_182, value_183, value_184)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l3388_65cb7297a8_4
                                    if value_186.tag != 7:
                                        raise PortableFault(1, None)
                                    value_187 = value_186._read(0)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell("LOG10E")
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = 0.4342944819032518
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_190,))
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(False)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(False)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(False)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_188, value_189, value_192, value_193, value_194, value_195)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l3388_65cb7297a8_4
                                    if value_197.tag != 7:
                                        raise PortableFault(1, None)
                                    value_198 = value_197._read(0)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell("LOG2E")
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = 1.4426950408889634
                                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_201,))
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(False)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(False)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(False)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_199, value_200, value_203, value_204, value_205, value_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l3388_65cb7297a8_4
                                    if value_208.tag != 7:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("SQRT1_2")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = 0.7071067811865476
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(False)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(False)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(False)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_210, value_211, value_214, value_215, value_216, value_217)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_219 = local_t2p_l3388_65cb7297a8_4
                                    if value_219.tag != 7:
                                        raise PortableFault(1, None)
                                    value_220 = value_219._read(0)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell("SQRT2")
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = 1.4142135623730951
                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(False)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(False)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(False)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_221, value_222, value_225, value_226, value_227, value_228)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_230 = local_t2p_l3388_65cb7297a8_4
                            value_231 = value_230.tag
                            value_232 = value_231 == 7
                            if value_232:
                                _stmt_stack.append([])
                                try:
                                    value_233 = local_t2p_l3388_65cb7297a8_4
                                    if value_233.tag != 7:
                                        raise PortableFault(1, None)
                                    value_234 = value_233._read(0)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell("Math")
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_235, value_236)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_238 = local_t2p_l3388_65cb7297a8_4
                            state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310.value = value_238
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
                value_239 = state.global_t2p_rt_core_ts_mathGlobalCache_14943____146112f310.get()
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

_linked_fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650 = False
def fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650(state, local_t2p_l3429_63710d4066_0, local_t2p_l3430_8832e9f036_1):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650"
    global _linked_fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_parseFloatCall_389023____d039baa650 = True
    with state._heap.frame(state, (local_t2p_l3429_63710d4066_0, local_t2p_l3430_8832e9f036_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3430_8832e9f036_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49(state, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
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

_linked_fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6 = False
def fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6(state, local_t2p_l3445_fef477ac8b_0, local_t2p_l3446_624f51f0cd_1, local_t2p_l3447_fb377e4c0a_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6"
    global _linked_fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6 = True
    with state._heap.frame(state, (local_t2p_l3445_fef477ac8b_0, local_t2p_l3446_624f51f0cd_1, local_t2p_l3447_fb377e4c0a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3445_fef477ac8b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3446_624f51f0cd_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3447_fb377e4c0a_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_5, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd = False
def fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd(state, local_t2p_l3506_929d39f650_0, local_t2p_l3507_bf992c9323_1):
    "Generated function: fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd"
    global _linked_fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd, unit_3d0c4d3b503e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd = True
    with state._heap.frame(state, (local_t2p_l3506_929d39f650_0, local_t2p_l3507_bf992c9323_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3508_14f6fda606_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3508_14f6fda606_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3508_14f6fda606_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3506_929d39f650_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3507_bf992c9323_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3(state, value_6, value_8, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l3508_14f6fda606_3
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_core_ts_t2p_top_405469____30867abc44 = False
def fn_t2p_rt_core_ts_t2p_top_405469____30867abc44(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405469____30867abc44"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405469____30867abc44, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405469____30867abc44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405469____30867abc44 = True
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
                value_3 = _Cell("Array.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d = False
def fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d(state, local_t2p_l3568_9929d6fc6f_0, local_t2p_l3569_ec4e60a7e1_1):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d, unit_4d89f1d7a209, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d = True
    with state._heap.frame(state, (local_t2p_l3568_9929d6fc6f_0, local_t2p_l3569_ec4e60a7e1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3569_ec4e60a7e1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee = False
def fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee(state, local_t2p_l3575_3c3b1571fb_0, local_t2p_l3576_49738b6733_1):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee = True
    with state._heap.frame(state, (local_t2p_l3575_3c3b1571fb_0, local_t2p_l3576_49738b6733_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3576_49738b6733_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3576_49738b6733_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                state._heap.poll()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5 = False
def fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5(state):
    "Generated function: fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5"
    global _linked_fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionConstructorCache__b140b49df5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_nextSymbolHash_16208___in_dae9df0c92(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_nextSymbolHash_16208___in_dae9df0c92"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288 = False
def fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288(state):
    "Generated function: fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288"
    global _linked_fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_iteratorPrototype_66758___6a42e7c288 = True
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

_linked_fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62 = False
def fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_270865_done___ini_164aa8ad62 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_270865____0ada79b9e9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6 = False
def fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272692_done___ini_25064a8bb6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155 = False
def fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274942_done___ini_32949b1155 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e(state)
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

def fn_t2p_rt_core_ts_realmJobs_401368___initia_5f2a3b3abe(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobs_401368___initia_5f2a3b3abe"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l23_70c7383ef8_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l23_70c7383ef8_1)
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
