# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _key_comparison

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096 = False
def fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096(state, local_t2p_l680_60d4bff0cf_0):
    "Generated function: fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096"
    global _linked_fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096 = True
    with state._heap.frame(state, (local_t2p_l680_60d4bff0cf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l680_60d4bff0cf_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[0].append(value_5)
                return value_5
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

def fn_t2p_rt_core_ts_propertyHash_20788____6f2d63a35c(state, local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_propertyHash_20788____6f2d63a35c"
    with state._heap.frame(state, (local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l724_f6c3da6884_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    try:
                        value_6 = local_t2p_l724_f6c3da6884_0.get()
                        if value_6.tag != 5:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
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
                value_10 = local_t2p_l724_f6c3da6884_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 != 4
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l724_f6c3da6884_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14.tag != 4:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_15 == ""
                    value_13 = value_16
                if value_13:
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
                value_17 = local_t2p_l725_4c74794d5e_1.get()
                value_18 = value_17 <= 64.0
                if value_18:
                    try:
                        value_19 = local_t2p_l724_f6c3da6884_0.get()
                        if value_19.tag != 4:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        value_21 = len(value_20)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        value_23 = float(value_22)
                        return value_23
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
                        value_24 = local_t2p_l724_f6c3da6884_0.get()
                        if value_24.tag != 4:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        value_26 = value_25.encode('utf-16-le')
                        def value_27(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_28 = value_27(value_26)
                        local_t2p_l726_e7c44aaf9c_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l726_e7c44aaf9c_28)
                    value_31 = value_30
                local_t2p_l727_e2574c6b2b_31 = value_31
                _roots.scopes[-1].append(local_t2p_l727_e2574c6b2b_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l727_e2574c6b2b_31
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                local_t2p_l728_caa1846780_37 = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_39 = local_t2p_l728_caa1846780_37
                value_40 = value_39 * 31.0
                value_41 = local_t2p_l727_e2574c6b2b_31
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = 0.0
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_45 = value_42.cells[value_44].get()
                value_46 = value_40 + value_45
                value_47 = value_46 * 31.0
                value_48 = local_t2p_l727_e2574c6b2b_31
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = local_t2p_l728_caa1846780_37
                value_51 = local_t2p_l728_caa1846780_37
                if 2.0 == 0.0:
                    value_52 = float('nan')
                else:
                    try:
                        value_52 = math.fmod(value_51, 2.0)
                    except ValueError:
                        value_52 = float('nan')
                value_53 = value_50 - value_52
                if 2.0 == 0.0:
                    value_54 = float('nan') if value_53 == 0.0 or math.isnan(value_53) else math.copysign(float('inf'), value_53 * math.copysign(1.0, 2.0))
                else:
                    value_54 = value_53 / 2.0
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                if value_56 < 0 or value_56 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_57 = value_49.cells[value_56].get()
                value_58 = value_47 + value_57
                value_59 = value_58 * 31.0
                value_60 = local_t2p_l727_e2574c6b2b_31
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                value_62 = local_t2p_l728_caa1846780_37
                value_63 = value_62 - 1.0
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
                value_67 = value_59 + value_66
                return value_67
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

_linked_fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d = False
def fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, local_t2p_l773_25a2d54c13_0, local_t2p_l774_f1bfee5ad1_1):
    "Generated function: fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d"
    global _linked_fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d = True
    with state._heap.frame(state, (local_t2p_l773_25a2d54c13_0, local_t2p_l774_f1bfee5ad1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l774_f1bfee5ad1_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                value_6 = value_5 != ""
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l773_25a2d54c13_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l774_f1bfee5ad1_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1(state, value_8, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l774_f1bfee5ad1_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                value_15 = value_14 != ""
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l774_f1bfee5ad1_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
                        value_19 = "t2p: " + value_18
                        value_20 = value_19 + " needs its original builtin value protocol"
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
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
                value_23 = local_t2p_l773_25a2d54c13_0.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                value_26 = _storage._copy_798546d244897c(value_25, False)
                local_t2p_l775_706758f197_26 = value_26
                _roots.scopes[-1].append(local_t2p_l775_706758f197_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l775_706758f197_26
                value_30 = _storage._read_tag_798546d244897c(value_28, _stmt_stack[-1])
                value_31 = value_30 == 31
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l774_f1bfee5ad1_1.get()
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                    _stmt_stack[-1].append(value_35)
                    value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                    value_37 = value_36 == 4
                    value_32 = value_37
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l773_25a2d54c13_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l774_f1bfee5ad1_1.get()
                        _stmt_stack[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        _stmt_stack[-1].append(value_42)
                        if value_42.tag != 4:
                            raise PortableFault(1, None)
                        value_43 = value_42._read(0)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_argumentAlias_25201____da00df1f7d(state, value_39, value_44)
                        local_t2p_l776_8a3d472d54_45 = value_45
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l776_8a3d472d54_45
                        value_48 = value_47 >= 0.0
                        if value_48:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l775_706758f197_26
                                if value_49.tag != 31:
                                    raise PortableFault(1, None)
                                value_50 = value_49.cells[0].get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l776_8a3d472d54_45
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
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.invoke()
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
                value_59 = local_t2p_l774_f1bfee5ad1_1.get()
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _roots.operands[0].append(value_62)
                return value_62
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

def fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1"
    with state._heap.frame(state, (local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l777_73013fae5a_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_798546d244897c(value_5, False)
                local_t2p_l779_c8c1da2317_6 = value_6
                _roots.scopes[-1].append(local_t2p_l779_c8c1da2317_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l778_53aa33fb10_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                value_11 = value_10 != ""
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l779_c8c1da2317_6
                    value_15 = _storage._read_tag_798546d244897c(value_13, _stmt_stack[-1])
                    value_16 = value_15 == 14
                    value_12 = value_16
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l779_c8c1da2317_6
                        if value_17.tag != 14:
                            raise PortableFault(1, None)
                        value_18 = value_17.cells[0].get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l778_53aa33fb10_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_23 = value_18.invoke(value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l778_53aa33fb10_1.get()
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[8].get() if value_25._addressed & (1 << 8) else value_25._fields[8])
                value_27 = value_26 != ""
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l779_c8c1da2317_6
                    value_31 = _storage._read_tag_798546d244897c(value_29, _stmt_stack[-1])
                    value_32 = value_31 == 33
                    value_28 = value_32
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l779_c8c1da2317_6
                        if value_33.tag != 33:
                            raise PortableFault(1, None)
                        value_34 = value_33.cells[0].get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l778_53aa33fb10_1.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_39 = value_34.invoke(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226 = False
def fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1):
    "Generated function: fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226"
    global _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226 = True
    with state._heap.frame(state, (local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1007_cf393ce8a8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("constructor")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1009_59750beb02_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1009_59750beb02_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1009_59750beb02_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    try:
                        value_12 = local_t2p_l1008_bf0a245b94_1.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[0].append(value_13)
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
                value_14 = local_t2p_l1009_59750beb02_7
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 != 6
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("The .constructor property is not an object")
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_17)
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
                value_19 = local_t2p_l1009_59750beb02_7
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("species")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1010_9d06159309_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1010_9d06159309_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1010_9d06159309_25
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l1010_9d06159309_25
                    value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                    value_33 = value_32 == 1
                    value_30 = value_33
                if value_30:
                    try:
                        value_34 = local_t2p_l1008_bf0a245b94_1.get()
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[0].append(value_35)
                        return value_35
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
                value_36 = local_t2p_l1010_9d06159309_25
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_38)
                if value_39:
                    try:
                        value_40 = local_t2p_l1010_9d06159309_25
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[0].append(value_41)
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
                value_42 = local_t2p_l1010_9d06159309_25
                value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                value_44 = value_43 == 6
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l1010_9d06159309_25
                    if value_46.tag != 6:
                        raise PortableFault(1, None)
                    value_47 = value_46._read(0)
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                    _stmt_stack[-1].append(value_49)
                    value_51 = _storage._read_tag_798546d244897c(value_49, _stmt_stack[-1])
                    value_52 = value_51 == 4
                    value_45 = value_52
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("t2p: species selection needs the source function constructor protocol")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        _roots.operands[0].append(value_54)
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
                value_55 = _Cell("object.constructor[Symbol.species] is not a constructor")
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_55)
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

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789(state, local_t2p_l1067_c3e4b71e2a_0):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789 = True
    with state._heap.frame(state, (local_t2p_l1067_c3e4b71e2a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1067_c3e4b71e2a_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac.get()
                    _stmt_stack[-1].append(value_4)
                    value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                else:
                    value_6 = state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_3 = value_7
                local_t2p_l1068_9c6f4a6a20_7 = value_3
                _roots.scopes[-1].append(local_t2p_l1068_9c6f4a6a20_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1068_9c6f4a6a20_7
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 0
                if value_11:
                    try:
                        value_12 = local_t2p_l1068_9c6f4a6a20_7
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[0].append(value_13)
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
                value_14 = local_t2p_l1067_c3e4b71e2a_0.get()
                if value_14:
                    value_15 = "AsyncGeneratorFunction"
                else:
                    value_15 = "GeneratorFunction"
                local_t2p_l1069_35e641afb9_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = value_23
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_24,))
                _stmt_stack[-1].append(value_25)
                local_t2p_l1070_222e61ecf2_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1070_222e61ecf2_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f(state)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1069_35e641afb9_15
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, [value_30])
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_28, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = value_33
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_34,))
                _stmt_stack[-1].append(value_35)
                local_t2p_l1071_f0f9021633_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1071_f0f9021633_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1070_222e61ecf2_25
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 != 6
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l1071_f0f9021633_35
                    value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                    value_43 = value_42 != 6
                    value_40 = value_43
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l1071_f0f9021633_35
                if value_45.tag != 6:
                    raise PortableFault(1, None)
                value_46 = value_45._read(0)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1069_35e641afb9_15
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(1.0)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_47, value_49, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1071_f0f9021633_35
                if value_52.tag != 6:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("prototype")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1070_222e61ecf2_25
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_54, value_55, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1070_222e61ecf2_25
                if value_63.tag != 6:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("constructor")
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l1071_f0f9021633_35
                value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_65, value_66, value_69, value_70, value_71, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l1070_222e61ecf2_25
                if value_74.tag != 6:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l1069_35e641afb9_15
                value_78 = value_77 + ".prototype"
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_76, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l1071_f0f9021633_35
                if value_81.tag != 6:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l1069_35e641afb9_15
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_83, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l1067_c3e4b71e2a_0.get()
                if value_87:
                    try:
                        value_88 = local_t2p_l1070_222e61ecf2_25
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac.value, value_89)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    try:
                        value_90 = local_t2p_l1070_222e61ecf2_25
                        value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde.value, value_91)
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
            try:
                value_92 = local_t2p_l1070_222e61ecf2_25
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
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

_linked_fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13 = False
def fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, local_t2p_l1232_a20fc405fc_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13"
    global _linked_fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13 = True
    with state._heap.frame(state, (local_t2p_l1232_a20fc405fc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1232_a20fc405fc_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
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

def fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, local_t2p_l1239_e2d518f83b_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1239_e2d518f83b_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            value_5 = "Symbol(" + value_4
            value_6 = value_5 + ")"
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1239_e2d518f83b_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802 = False
def fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802(state, local_t2p_l1355_cc238665f7_0, local_t2p_l1356_f950d85c5f_1):
    "Generated function: fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802"
    global _linked_fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802 = True
    with state._heap.frame(state, (local_t2p_l1355_cc238665f7_0, local_t2p_l1356_f950d85c5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1356_f950d85c5f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1357_64ca0be185_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1357_64ca0be185_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.ownKeys called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l1357_64ca0be185_6
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_17)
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

_linked_fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823 = False
def fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, local_t2p_l1362_19ec6714a5_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823"
    global _linked_fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823 = True
    with state._heap.frame(state, (local_t2p_l1362_19ec6714a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1362_19ec6714a5_0.get()
                    value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
                    local_t2p_l1363_a1cdd80621_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1363_a1cdd80621_3
                    value_6 = value_5 == 0
                    if value_6:
                        try:
                            return "undefined"
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l1363_a1cdd80621_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "object"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l1363_a1cdd80621_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1363_a1cdd80621_3
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return("boolean")
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
                                    else:
                                        def value_12():
                                            nonlocal local_t2p_l1363_a1cdd80621_3
                                            with _roots.heap.statement_context:
                                                value_13 = local_t2p_l1363_a1cdd80621_3
                                                value_14 = value_13 == 3
                                                if value_14:
                                                    with _roots.heap.statement_context:
                                                        raise _Return("number")
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_15 = local_t2p_l1363_a1cdd80621_3
                                                        value_16 = value_15 == 4
                                                        if value_16:
                                                            with _roots.heap.statement_context:
                                                                raise _Return("string")
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_17 = local_t2p_l1363_a1cdd80621_3
                                                                value_18 = value_17 == 5
                                                                if value_18:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("symbol")
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_19 = local_t2p_l1363_a1cdd80621_3
                                                                        value_20 = value_19 == 6
                                                                        if value_20:
                                                                            with _roots.heap.statement_context:
                                                                                value_21 = local_t2p_l1362_19ec6714a5_0.get()
                                                                                _stmt_stack[-1].append(value_21)
                                                                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                                                                _stmt_stack[-1].append(value_22)
                                                                                value_23 = _Cell(value_22)
                                                                                _stmt_stack[-1].append(value_23)
                                                                                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_23)
                                                                                if value_24:
                                                                                    def value_25():
                                                                                        nonlocal local_t2p_l1363_a1cdd80621_3
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return("function")
                                                                                    value_25()
                                                                                else:
                                                                                    pass
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return("object")
                                                                        else:
                                                                            pass
                                        value_12()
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

_linked_fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf = False
def fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, local_t2p_l1365_b7974e2deb_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf"
    global _linked_fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf = True
    with state._heap.frame(state, (local_t2p_l1365_b7974e2deb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1365_b7974e2deb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l1365_b7974e2deb_0.get()
                        if value_5.tag != 4:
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
                value_7 = _Cell("t2p: a value the compiler types as string is not a string")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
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
                return ""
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

_linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d = False
def fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, local_t2p_l1385_7ba36f6e3a_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d"
    global _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d = True
    with state._heap.frame(state, (local_t2p_l1385_7ba36f6e3a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1385_7ba36f6e3a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_4)
                local_t2p_l1386_3afbee3b07_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1386_3afbee3b07_5
                value_8 = local_t2p_l1386_3afbee3b07_5
                value_9 = value_7 != value_8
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
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1386_3afbee3b07_5
                if 0.0 == 0.0:
                    value_11 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_11 = 1.0 / 0.0
                value_12 = value_10 == value_11
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l1386_3afbee3b07_5
                    value_15 = -(1.0)
                    if 0.0 == 0.0:
                        value_16 = float('nan') if value_15 == 0.0 or math.isnan(value_15) else math.copysign(float('inf'), value_15 * math.copysign(1.0, 0.0))
                    else:
                        value_16 = value_15 / 0.0
                    value_17 = value_14 == value_16
                    value_13 = value_17
                if value_13:
                    try:
                        value_18 = local_t2p_l1386_3afbee3b07_5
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
            try:
                value_19 = local_t2p_l1386_3afbee3b07_5
                value_20 = local_t2p_l1386_3afbee3b07_5
                if 1.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 1.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = value_19 - value_21
                return value_22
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

_linked_fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955 = False
def fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955(state, local_t2p_l1387_105cce1737_0, local_t2p_l1388_4c3a0f93fa_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955"
    global _linked_fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _key_comparison.equal(local_t2p_l1387_105cce1737_0.get(), local_t2p_l1388_4c3a0f93fa_1, 'zero')
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1387_105cce1737_0, local_t2p_l1388_4c3a0f93fa_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1387_105cce1737_0, local_t2p_l1388_4c3a0f93fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1387_105cce1737_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1388_4c3a0f93fa_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 3
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l1387_105cce1737_0.get()
                        if value_10.tag != 3:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = local_t2p_l1388_4c3a0f93fa_1.get()
                        if value_12.tag != 3:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_11 == value_13
                        value_15 = value_14
                        if not value_14:
                            value_16 = local_t2p_l1387_105cce1737_0.get()
                            if value_16.tag != 3:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            value_18 = local_t2p_l1387_105cce1737_0.get()
                            if value_18.tag != 3:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            value_20 = value_17 != value_19
                            value_21 = value_20
                            if value_20:
                                value_22 = local_t2p_l1388_4c3a0f93fa_1.get()
                                if value_22.tag != 3:
                                    raise PortableFault(1, None)
                                value_23 = value_22._read(0)
                                value_24 = local_t2p_l1388_4c3a0f93fa_1.get()
                                if value_24.tag != 3:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                value_26 = value_23 != value_25
                                value_21 = value_26
                            value_15 = value_21
                        return value_15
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
                value_27 = local_t2p_l1387_105cce1737_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1388_4c3a0f93fa_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, value_29, value_32)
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

_linked_fn_t2p_rt_core_ts_str_110259____6f5e9691a4 = False
def fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, local_t2p_l1399_366d1f1bdd_0, local_t2p_l1400_13202c67ed_1, local_t2p_l1401_297f19986d_2):
    "Generated function: fn_t2p_rt_core_ts_str_110259____6f5e9691a4"
    global _linked_fn_t2p_rt_core_ts_str_110259____6f5e9691a4, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_str_110259____6f5e9691a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_str_110259____6f5e9691a4 = True
    with state._heap.frame(state, (local_t2p_l1399_366d1f1bdd_0, local_t2p_l1400_13202c67ed_1, local_t2p_l1401_297f19986d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1399_366d1f1bdd_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1400_13202c67ed_1.get()
                value_7 = value_6
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = local_t2p_l1401_297f19986d_2.get()
                value_10 = value_9
                if math.isnan(value_10):
                    value_10 = 0
                elif math.isinf(value_10):
                    value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                else:
                    value_10 = int(value_10)
                value_11 = int(value_10) & ((1 << 64) - 1)
                if value_8 < 0 or value_11 < value_8 or value_11 > len(value_5.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_12 = _roots.keep(bytearray())
                for value_13 in range(value_8, value_11):
                    value_14 = _roots.keep(value_5.cells[value_13].get())
                    if not (0 <= value_14 <= 65535) or int(value_14) != value_14:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_15 = int(value_14)
                    value_12.append(value_15 & 255)
                    value_12.append(value_15 >> 8)
                try:
                    value_16 = value_12.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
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

_linked_fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef = False
def fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef(state, local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1):
    "Generated function: fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef"
    global _linked_fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_regExpUnlinked_111378____06f2e8a1ef = True
    with state._heap.frame(state, (local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: the RegExp source runtime has not been linked")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051 = False
def fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051(state, local_t2p_l1498_b2674d39a4_0, local_t2p_l1499_42784488eb_1):
    "Generated function: fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051"
    global _linked_fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051 = True
    with state._heap.frame(state, (local_t2p_l1498_b2674d39a4_0, local_t2p_l1499_42784488eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1498_b2674d39a4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("substr")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1500_256fbf4309_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1500_256fbf4309_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1499_42784488eb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1500_256fbf4309_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_13, value_19, value_20)
                local_t2p_l1501_29f929da22_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1499_42784488eb_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1502_4282b984c5_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1502_4282b984c5_26
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    value_32 = local_t2p_l1500_256fbf4309_7
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_31 = value_36
                else:
                    value_37 = local_t2p_l1502_4282b984c5_26
                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_39)
                    value_31 = value_40
                local_t2p_l1503_c15165fe78_40 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1501_29f929da22_21
                value_43 = local_t2p_l1503_c15165fe78_40
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(0.0)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1500_256fbf4309_7
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = len(value_47.cells)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = float(value_49)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_44, value_45, value_51)
                value_53 = value_42 + value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1501_29f929da22_21
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l1500_256fbf4309_7
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = len(value_58.cells)
                value_60 = int(value_59) & ((1 << 64) - 1)
                value_61 = float(value_60)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_54, value_56, value_62)
                local_t2p_l1504_5bcf5dec1c_63 = value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l1500_256fbf4309_7
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l1501_29f929da22_21
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l1504_5bcf5dec1c_63
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_66, value_68, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e = False
def fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e(state, local_t2p_l1713_0e73cc2573_0, local_t2p_l1714_0656b8ade9_1):
    "Generated function: fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e"
    global _linked_fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e = True
    with state._heap.frame(state, (local_t2p_l1713_0e73cc2573_0, local_t2p_l1714_0656b8ade9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1714_0656b8ade9_1.get()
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
                    try:
                        value_9 = ""
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        _roots.operands[0].append(value_10)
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
                value_11 = local_t2p_l1714_0656b8ade9_1.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = 0.0
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_15 = value_12.cells[value_14].get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                local_t2p_l1715_87f095d5a5_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1715_87f095d5a5_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1715_87f095d5a5_16
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 5
                if value_20:
                    value_22 = local_t2p_l1715_87f095d5a5_16
                    if value_22.tag != 5:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_24)
                    value_21 = value_25
                else:
                    value_26 = local_t2p_l1715_87f095d5a5_16
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_28)
                    value_21 = value_29
                value_30 = _Cell(value_21)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1 = False
def fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1(state, local_t2p_l1830_6c6df83558_0, local_t2p_l1831_e26e602319_1):
    "Generated function: fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1"
    global _linked_fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1 = True
    with state._heap.frame(state, (local_t2p_l1830_6c6df83558_0, local_t2p_l1831_e26e602319_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1830_6c6df83558_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1832_71b22adde8_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1831_e26e602319_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1833_9d67f16946_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1833_9d67f16946_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1833_9d67f16946_11
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1831_e26e602319_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1834_3aa752bfd6_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1834_3aa752bfd6_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1835_90b486be38_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l1835_90b486be38_21
                            value_24 = local_t2p_l1832_71b22adde8_6
                            value_25 = value_23 < value_24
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
                                value_27 = local_t2p_l1830_6c6df83558_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l1835_90b486be38_21
                                        local_t2p_l1836_728bf8f32b_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l1836_728bf8f32b_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l1836_728bf8f32b_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_29, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l1833_9d67f16946_11
                                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l1834_3aa752bfd6_20
                                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            nonlocal local_t2p_l1832_71b22adde8_6, local_t2p_l1835_90b486be38_21
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_48 = local_t2p_l1830_6c6df83558_0.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l1835_90b486be38_21
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_50, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l1835_90b486be38_21
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = local_t2p_l1830_6c6df83558_0.get()
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                                    local_t2p_l1837_6226aaa3da_62 = _roots.bind(_Cell(value_62))
                                                value_64 = _roots.keep(local_t2p_l1837_6226aaa3da_62)
                                                value_65 = value_64
                                            return value_65
                                        value_66 = _roots.keep(value_47())
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_43, value_46, value_67)
                                        _stmt_stack[-1].append(value_68)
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
                                value_69 = local_t2p_l1835_90b486be38_21
                                value_70 = value_69 + 1.0
                                local_t2p_l1835_90b486be38_21 = value_70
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
                value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695 = False
def fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695(state, local_t2p_l1862_6ea945241b_0, local_t2p_l1863_e76151f006_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695"
    global _linked_fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695 = True
    with state._heap.frame(state, (local_t2p_l1862_6ea945241b_0, local_t2p_l1863_e76151f006_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1862_6ea945241b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1864_a067946e3c_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1863_e76151f006_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1865_3054ec7dc7_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1865_3054ec7dc7_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1865_3054ec7dc7_11
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1863_e76151f006_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1866_e0aae943ee_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1866_e0aae943ee_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1867_e9ac9d80de_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l1867_e9ac9d80de_21
                            value_24 = local_t2p_l1864_a067946e3c_6
                            value_25 = value_23 < value_24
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
                                value_27 = local_t2p_l1865_3054ec7dc7_11
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l1866_e0aae943ee_20
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l1862_6ea945241b_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l1867_e9ac9d80de_21
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l1867_e9ac9d80de_21
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l1862_6ea945241b_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _roots.keep(_Vector([value_39, value_43, value_46], 3))
                                        local_t2p_l1868_f25c87dba6_47 = _roots.bind(_Cell(value_47))
                                    value_49 = _roots.keep(local_t2p_l1868_f25c87dba6_47)
                                    value_50 = value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_29, value_32, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_53)
                                if value_54:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l1867_e9ac9d80de_21
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        _roots.operands[0].append(value_57)
                                        return value_57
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
                                value_58 = local_t2p_l1867_e9ac9d80de_21
                                value_59 = value_58 + 1.0
                                local_t2p_l1867_e9ac9d80de_21 = value_59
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
                value_60 = -(1.0)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237 = False
def fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237(state, local_t2p_l1895_7046e2934f_0, local_t2p_l1896_d8e19aa529_1, local_t2p_l1897_b3d2fb176d_2, local_t2p_l1898_567562dcd4_3, local_t2p_l1899_e0223ac5aa_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237"
    global _linked_fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237 = True
    with state._heap.frame(state, (local_t2p_l1895_7046e2934f_0, local_t2p_l1896_d8e19aa529_1, local_t2p_l1897_b3d2fb176d_2, local_t2p_l1898_567562dcd4_3, local_t2p_l1899_e0223ac5aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l1899_e0223ac5aa_4.get()
                value_7 = local_t2p_l1898_567562dcd4_3.get()
                value_8 = value_6 < value_7
                if value_8:
                    with _roots.heap.statement_context:
                        try:
                            value_9 = local_t2p_l1897_b3d2fb176d_2.get()
                            local_t2p_l1900_6b9eb2f883_9 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_11 = local_t2p_l1900_6b9eb2f883_9
                                    value_12 = local_t2p_l1896_d8e19aa529_1.get()
                                    value_13 = local_t2p_l1898_567562dcd4_3.get()
                                    value_14 = value_12 - value_13
                                    value_15 = value_11 < value_14
                                    value_16 = value_15
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_16:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_17():
                                                nonlocal local_t2p_l1900_6b9eb2f883_9
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_18 = local_t2p_l1900_6b9eb2f883_9
                                                        value_19 = local_t2p_l1898_567562dcd4_3.get()
                                                        value_20 = value_18 + value_19
                                                        local_t2p_l1901_1e9e4abafe_20 = value_20
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_22 = local_t2p_l1901_1e9e4abafe_20
                                                    value_23 = value_22 == 0.0
                                                    if value_23:
                                                        value_24 = "0"
                                                    else:
                                                        value_25 = local_t2p_l1901_1e9e4abafe_20
                                                        value_26 = _roots.keep(_t2p_float_text(value_25, 64, "Decimal"))
                                                        value_24 = value_26
                                                    value_27 = _roots.keep(value_24)
                                                return value_27
                                            value_28 = _roots.keep(value_17())
                                            value_29 = "" + value_28
                                            value_30 = _Cell(value_29)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            local_t2p_l1902_d8903ce474_31 = _roots.bind(_Cell(value_31))
                                        with _roots.heap.statement_context:
                                            def value_33():
                                                nonlocal local_t2p_l1900_6b9eb2f883_9
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_34 = local_t2p_l1900_6b9eb2f883_9
                                                        value_35 = local_t2p_l1899_e0223ac5aa_4.get()
                                                        value_36 = value_34 + value_35
                                                        local_t2p_l1903_468bfb5cb5_36 = value_36
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_38 = local_t2p_l1903_468bfb5cb5_36
                                                    value_39 = value_38 == 0.0
                                                    if value_39:
                                                        value_40 = "0"
                                                    else:
                                                        value_41 = local_t2p_l1903_468bfb5cb5_36
                                                        value_42 = _roots.keep(_t2p_float_text(value_41, 64, "Decimal"))
                                                        value_40 = value_42
                                                    value_43 = _roots.keep(value_40)
                                                return value_43
                                            value_44 = _roots.keep(value_33())
                                            value_45 = "" + value_44
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            local_t2p_l1904_b6d0284e8d_47 = _roots.bind(_Cell(value_47))
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l1895_7046e2934f_0.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = local_t2p_l1902_d8903ce474_31.get()
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_51, value_54)
                                            if value_55:
                                                def value_56():
                                                    nonlocal local_t2p_l1900_6b9eb2f883_9
                                                    with _roots.heap.statement_context:
                                                        value_57 = local_t2p_l1895_7046e2934f_0.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l1904_b6d0284e8d_47.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l1895_7046e2934f_0.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l1902_d8903ce474_31.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_65, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(True)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_59, value_62, value_70, value_71)
                                                value_56()
                                            else:
                                                def value_73():
                                                    nonlocal local_t2p_l1900_6b9eb2f883_9
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l1895_7046e2934f_0.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l1904_b6d0284e8d_47.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(True)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_76, value_79, value_80)
                                                value_73()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_82 = local_t2p_l1900_6b9eb2f883_9
                                        value_83 = value_82 + 1.0
                                        local_t2p_l1900_6b9eb2f883_9 = value_83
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
                            value_84 = local_t2p_l1896_d8e19aa529_1.get()
                            local_t2p_l1905_5545156cf8_84 = value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_86 = local_t2p_l1905_5545156cf8_84
                                    value_87 = local_t2p_l1896_d8e19aa529_1.get()
                                    value_88 = local_t2p_l1898_567562dcd4_3.get()
                                    value_89 = value_87 - value_88
                                    value_90 = local_t2p_l1899_e0223ac5aa_4.get()
                                    value_91 = value_89 + value_90
                                    value_92 = value_86 > value_91
                                    value_93 = value_92
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_93:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l1895_7046e2934f_0.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        def value_97():
                                            nonlocal local_t2p_l1905_5545156cf8_84
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_98 = local_t2p_l1905_5545156cf8_84
                                                    value_99 = value_98 - 1.0
                                                    local_t2p_l1906_a90da381cf_99 = value_99
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_101 = local_t2p_l1906_a90da381cf_99
                                                value_102 = value_101 == 0.0
                                                if value_102:
                                                    value_103 = "0"
                                                else:
                                                    value_104 = local_t2p_l1906_a90da381cf_99
                                                    value_105 = _roots.keep(_t2p_float_text(value_104, 64, "Decimal"))
                                                    value_103 = value_105
                                                value_106 = _roots.keep(value_103)
                                            return value_106
                                        value_107 = _roots.keep(value_97())
                                        value_108 = "" + value_107
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e(state, value_96, value_109, value_110)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_112 = local_t2p_l1905_5545156cf8_84
                                        value_113 = value_112 - 1.0
                                        local_t2p_l1905_5545156cf8_84 = value_113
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
                    with _roots.heap.statement_context:
                        value_114 = local_t2p_l1899_e0223ac5aa_4.get()
                        value_115 = local_t2p_l1898_567562dcd4_3.get()
                        value_116 = value_114 > value_115
                        if value_116:
                            with _roots.heap.statement_context:
                                try:
                                    value_117 = local_t2p_l1896_d8e19aa529_1.get()
                                    value_118 = local_t2p_l1898_567562dcd4_3.get()
                                    value_119 = value_117 - value_118
                                    local_t2p_l1907_0528553063_119 = value_119
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_121 = local_t2p_l1907_0528553063_119
                                            value_122 = local_t2p_l1897_b3d2fb176d_2.get()
                                            value_123 = value_121 > value_122
                                            value_124 = value_123
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_124:
                                            break
                                        try:
                                            def value_125():
                                                nonlocal local_t2p_l1907_0528553063_119
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_126 = local_t2p_l1907_0528553063_119
                                                                value_127 = local_t2p_l1898_567562dcd4_3.get()
                                                                value_128 = value_126 + value_127
                                                                value_129 = value_128 - 1.0
                                                                local_t2p_l1908_5cafaa0419_129 = value_129
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_131 = local_t2p_l1908_5cafaa0419_129
                                                            value_132 = value_131 == 0.0
                                                            if value_132:
                                                                value_133 = "0"
                                                            else:
                                                                value_134 = local_t2p_l1908_5cafaa0419_129
                                                                value_135 = _roots.keep(_t2p_float_text(value_134, 64, "Decimal"))
                                                                value_133 = value_135
                                                            value_136 = _roots.keep(value_133)
                                                        value_137 = "" + value_136
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        local_t2p_l1909_ee6cc7fb0c_139 = value_139
                                                        _roots.scopes[-1].append(local_t2p_l1909_ee6cc7fb0c_139)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_141 = local_t2p_l1907_0528553063_119
                                                                value_142 = local_t2p_l1899_e0223ac5aa_4.get()
                                                                value_143 = value_141 + value_142
                                                                value_144 = value_143 - 1.0
                                                                local_t2p_l1910_b534dde5ce_144 = value_144
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_146 = local_t2p_l1910_b534dde5ce_144
                                                            value_147 = value_146 == 0.0
                                                            if value_147:
                                                                value_148 = "0"
                                                            else:
                                                                value_149 = local_t2p_l1910_b534dde5ce_144
                                                                value_150 = _roots.keep(_t2p_float_text(value_149, 64, "Decimal"))
                                                                value_148 = value_150
                                                            value_151 = _roots.keep(value_148)
                                                        value_152 = "" + value_151
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        local_t2p_l1911_b649cd1f4c_154 = value_154
                                                        _roots.scopes[-1].append(local_t2p_l1911_b649cd1f4c_154)
                                                    with _roots.heap.statement_context:
                                                        value_156 = local_t2p_l1895_7046e2934f_0.get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l1909_ee6cc7fb0c_139
                                                        value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = _Cell(value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_158, value_161)
                                                        if value_162:
                                                            with _roots.heap.statement_context:
                                                                value_163 = local_t2p_l1895_7046e2934f_0.get()
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = local_t2p_l1911_b649cd1f4c_154
                                                                value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = _Cell(value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = local_t2p_l1895_7046e2934f_0.get()
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell(value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = local_t2p_l1909_ee6cc7fb0c_139
                                                                value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _Cell(value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_171, value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = _Cell(value_175)
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = _Cell(True)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_165, value_168, value_176, value_177)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_179 = local_t2p_l1895_7046e2934f_0.get()
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = local_t2p_l1911_b649cd1f4c_154
                                                                value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(True)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_181, value_184, value_185)
                                            value_125()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_187():
                                                nonlocal local_t2p_l1907_0528553063_119
                                                try:
                                                    value_188 = local_t2p_l1907_0528553063_119
                                                    value_189 = value_188 - 1.0
                                                    local_t2p_l1907_0528553063_119 = value_189
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_187()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23 = False
def fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23(state, local_t2p_l2023_216a383f8e_0, local_t2p_l2024_1b5c157ef9_1, local_t2p_l2025_8c86e5e9eb_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23"
    global _linked_fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23 = True
    with state._heap.frame(state, (local_t2p_l2023_216a383f8e_0, local_t2p_l2024_1b5c157ef9_1, local_t2p_l2025_8c86e5e9eb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2023_216a383f8e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l2025_8c86e5e9eb_2.get()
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
                value_8 = local_t2p_l2023_216a383f8e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("configurable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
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
                value_15 = local_t2p_l2024_1b5c157ef9_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("configurable")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_17, value_18)
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l2024_1b5c157ef9_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("configurable")
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_26)
                    value_20 = value_27
                if value_20:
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
                value_28 = local_t2p_l2024_1b5c157ef9_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("enumerable")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_30, value_31)
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l2024_1b5c157ef9_1.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_36, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                    value_41 = local_t2p_l2023_216a383f8e_0.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_46)
                    value_48 = value_40 != value_47
                    value_33 = value_48
                if value_33:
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
                value_49 = local_t2p_l2023_216a383f8e_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("get")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_51, value_52)
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l2023_216a383f8e_0.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell("set")
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_57, value_58)
                    value_54 = value_59
                local_t2p_l2026_c3ce8ca4e1_59 = value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l2024_1b5c157ef9_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("get")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_63, value_64)
                value_66 = value_65
                if not value_65:
                    value_67 = local_t2p_l2024_1b5c157ef9_1.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell("set")
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_69, value_70)
                    value_66 = value_71
                local_t2p_l2027_7b6740b37e_71 = value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l2024_1b5c157ef9_1.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("value")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_75, value_76)
                value_78 = value_77
                if not value_77:
                    value_79 = local_t2p_l2024_1b5c157ef9_1.get()
                    _stmt_stack[-1].append(value_79)
                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell("writable")
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_81, value_82)
                    value_78 = value_83
                local_t2p_l2028_c3e23506d4_83 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2027_7b6740b37e_71
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l2028_c3e23506d4_83
                    value_86 = value_87
                value_88 = value_86
                if value_86:
                    value_89 = local_t2p_l2027_7b6740b37e_71
                    value_90 = local_t2p_l2026_c3ce8ca4e1_59
                    value_91 = value_89 != value_90
                    value_88 = value_91
                if value_88:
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
                value_92 = local_t2p_l2026_c3ce8ca4e1_59
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l2024_1b5c157ef9_1.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("get")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_95, value_96)
                        value_98 = value_97
                        if value_97:
                            value_99 = local_t2p_l2024_1b5c157ef9_1.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("get")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l2023_216a383f8e_0.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("get")
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_107, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_104, value_110)
                            value_112 = not (value_111)
                            value_98 = value_112
                        if value_98:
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
                        value_113 = local_t2p_l2024_1b5c157ef9_1.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("set")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_115, value_116)
                        value_118 = value_117
                        if value_117:
                            value_119 = local_t2p_l2024_1b5c157ef9_1.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell("set")
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_121, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l2023_216a383f8e_0.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell("set")
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_127, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_124, value_130)
                            value_132 = not (value_131)
                            value_118 = value_132
                        if value_118:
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
                        value_133 = local_t2p_l2023_216a383f8e_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("writable")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_138)
                        value_140 = not (value_139)
                        if value_140:
                            _stmt_stack.append([])
                            try:
                                value_141 = local_t2p_l2024_1b5c157ef9_1.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("writable")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_143, value_144)
                                value_146 = value_145
                                if value_145:
                                    value_147 = local_t2p_l2024_1b5c157ef9_1.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("writable")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_149, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_152)
                                    value_146 = value_153
                                if value_146:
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
                                value_154 = local_t2p_l2024_1b5c157ef9_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell("value")
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_156, value_157)
                                value_159 = value_158
                                if value_158:
                                    value_160 = local_t2p_l2024_1b5c157ef9_1.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell("value")
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_162, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l2023_216a383f8e_0.get()
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell("value")
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_168, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_165, value_171)
                                    value_173 = not (value_172)
                                    value_159 = value_173
                                if value_159:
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

_linked_fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f = False
def fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f(state, local_t2p_l2060_27627d0809_0, local_t2p_l2061_8bd6a5e5f5_1):
    "Generated function: fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f"
    global _linked_fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f = True
    with state._heap.frame(state, (local_t2p_l2060_27627d0809_0, local_t2p_l2061_8bd6a5e5f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2061_8bd6a5e5f5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2062_97c7cb64ef_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2062_97c7cb64ef_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2062_97c7cb64ef_6
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2062_97c7cb64ef_6
                        value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                        value_15 = value_14 == 6
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = _Cell("t2p: Reflect.apply object diagnostics need native inspection")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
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
                        value_18 = local_t2p_l2062_97c7cb64ef_6
                        value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                        value_20 = value_19 == 1
                        if value_20:
                            value_21 = "null"
                        else:
                            value_22 = local_t2p_l2062_97c7cb64ef_6
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_24)
                            value_26 = "a " + value_25
                            value_21 = value_26
                        local_t2p_l2063_eb7db15486_26 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2062_97c7cb64ef_6
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_30)
                        value_32 = "Function.prototype.apply was called on " + value_31
                        value_33 = value_32 + ", which is "
                        value_34 = local_t2p_l2063_eb7db15486_26
                        value_35 = value_33 + value_34
                        value_36 = value_35 + " and not a function"
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_37)
                        _stmt_stack[-1].append(value_38)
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
                value_39 = local_t2p_l2062_97c7cb64ef_6
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2061_8bd6a5e5f5_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(1.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2061_8bd6a5e5f5_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(2.0)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("Reflect.apply")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_41, value_46, value_54)
                _stmt_stack[-1].append(value_55)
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

_linked_fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c = False
def fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c(state, local_t2p_l2117_42f2b061dc_0, local_t2p_l2118_3a811a72ad_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c"
    global _linked_fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c = True
    with state._heap.frame(state, (local_t2p_l2117_42f2b061dc_0, local_t2p_l2118_3a811a72ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2117_42f2b061dc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("has")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2119_d25c22f72e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2119_d25c22f72e_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2119_d25c22f72e_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                local_t2p_l2120_0c71126b93_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2120_0c71126b93_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = local_t2p_l2119_d25c22f72e_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                local_t2p_l2121_c76f1d3870_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2121_c76f1d3870_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2121_c76f1d3870_17
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("has")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyTrap_169531____68c80fef95(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l2122_6c96736bc2_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2122_6c96736bc2_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2122_6c96736bc2_23
                value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                value_27 = value_26 == 0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2120_0c71126b93_12
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l2118_3a811a72ad_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_30, value_33)
                        return value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l2122_6c96736bc2_23
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2121_c76f1d3870_17
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l2120_0c71126b93_12
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        value_43 = _Cell(value_42)
                        value_44 = local_t2p_l2118_3a811a72ad_1.get()
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        value_46 = _Cell(value_45)
                        value_47 = _Vector([value_43, value_46], 2)
                        local_t2p_l2123_8a9aa65f75_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l2123_8a9aa65f75_47)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_37, value_40, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_53)
                if value_54:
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
                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    try:
                        value_57 = local_t2p_l2120_0c71126b93_12
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        value_59 = _Cell(value_58)
                        value_60 = local_t2p_l2118_3a811a72ad_1.get()
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        value_62 = _Cell(value_61)
                        value_63 = _Vector([value_59, value_62], 2)
                        local_t2p_l2124_0126ad29f4_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l2124_0126ad29f4_63)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_56, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l2125_8e365ce96a_68 = value_68
                _roots.scopes[-1].append(local_t2p_l2125_8e365ce96a_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2125_8e365ce96a_68
                value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                value_72 = value_71 != 0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l2125_8e365ce96a_68
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("configurable")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_78)
                        value_80 = not (value_79)
                        if value_80:
                            _stmt_stack.append([])
                            try:
                                value_81 = local_t2p_l2118_3a811a72ad_1.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_83)
                                value_85 = "'has' on proxy: trap returned falsish for property '" + value_84
                                value_86 = value_85 + "' which exists in the proxy target as non-configurable"
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_87)
                                _stmt_stack[-1].append(value_88)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = local_t2p_l2120_0c71126b93_12
                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, value_91)
                        value_93 = not (value_92)
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l2118_3a811a72ad_1.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_96)
                                value_98 = "'has' on proxy: trap returned falsish for property '" + value_97
                                value_99 = value_98 + "' but the proxy target is not extensible"
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_100)
                                _stmt_stack[-1].append(value_101)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd = False
def fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd(state, local_t2p_l2187_98a3ab2c70_0, local_t2p_l2188_503b36c4b5_1, local_t2p_l2189_c95ce782d4_2, local_t2p_l2190_68946f6079_3):
    "Generated function: fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd"
    global _linked_fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd = True
    with state._heap.frame(state, (local_t2p_l2187_98a3ab2c70_0, local_t2p_l2188_503b36c4b5_1, local_t2p_l2189_c95ce782d4_2, local_t2p_l2190_68946f6079_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2188_503b36c4b5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(31, [value_10])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_8, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2191_fdd3f9dae6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2191_fdd3f9dae6_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l2191_fdd3f9dae6_13
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(7).value = "Arguments"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2192_5d1ef80db9_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l2192_5d1ef80db9_19
                            value_22 = local_t2p_l2187_98a3ab2c70_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l2191_fdd3f9dae6_13
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = local_t2p_l2192_5d1ef80db9_19
                                        local_t2p_l2193_ac1846a32d_31 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_33 = local_t2p_l2193_ac1846a32d_31
                                    value_34 = value_33 == 0.0
                                    if value_34:
                                        value_35 = "0"
                                    else:
                                        value_36 = local_t2p_l2193_ac1846a32d_31
                                        value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                        value_35 = value_37
                                    value_38 = _roots.keep(value_35)
                                value_39 = "" + value_38
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l2187_98a3ab2c70_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l2192_5d1ef80db9_19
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
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(True)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, value_30, value_42, value_50, value_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = local_t2p_l2192_5d1ef80db9_19
                                value_54 = value_53 + 1.0
                                local_t2p_l2192_5d1ef80db9_19 = value_54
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
                value_55 = local_t2p_l2191_fdd3f9dae6_13
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("length")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l2187_98a3ab2c70_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = len(value_61.cells)
                value_63 = int(value_62) & ((1 << 64) - 1)
                value_64 = float(value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, value_56, value_59, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2191_fdd3f9dae6_13
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("iterator")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("values")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(False)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, value_71, value_74, value_81, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l2189_c95ce782d4_2.get()
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l2191_fdd3f9dae6_13
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                        _stmt_stack[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_89 = _Cell("callee")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _stmt_stack[-1].append(value_91)
                                value_92 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                _stmt_stack[-1].append(value_93)
                                value_94 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_90, value_91, value_93, value_95, True, False, False, False, ""))
                                local_t2p_l2194_af407fae4f_96 = _roots.bind(_Cell(value_96))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l2194_af407fae4f_96)
                            value_99 = value_98
                        value_100 = value_88.capacity
                        try:
                            value_88.cells.append(_Cell(value_99))
                            value_101 = len(value_88.cells)
                            value_88.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                            if value_88.capacity != value_100:
                                value_88.owner = object()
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
                        value_102 = local_t2p_l2191_fdd3f9dae6_13
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("callee")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l2190_68946f6079_3.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, value_103, value_106, value_109, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l2191_fdd3f9dae6_13
                value_113 = value_112
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_113,))
                _roots.operands[0].append(value_114)
                return value_114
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

_linked_fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7 = False
def fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea = False
def fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("reduce")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59 = False
def fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("replaceAll")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringReplaceAll_125204___a8d12d44f1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198 = False
def fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("matchAll")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353 = False
def fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_188231____a16e7de353 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4 = False
def fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4, unit_51fda80c043a, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f = False
def fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f(state, local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f"
    global _linked_fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f = True
    with state._heap.frame(state, (local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2243_4c84cda429_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Map")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d = False
def fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d(state, local_t2p_l2290_6d1b98ad54_0):
    "Generated function: fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d"
    global _linked_fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSpread_201489____a765c2949d = True
    with state._heap.frame(state, (local_t2p_l2290_6d1b98ad54_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2290_6d1b98ad54_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2291_f043f8c07b_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2292_b2ab7afeb7_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2292_b2ab7afeb7_7)
                    value_10 = value_9
                local_t2p_l2293_7ff8aea2ec_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2293_7ff8aea2ec_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2291_f043f8c07b_5
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_14, value_15)
                local_t2p_l2294_fa6268923a_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_18 = local_t2p_l2294_fa6268923a_16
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
                            value_21 = local_t2p_l2293_7ff8aea2ec_10
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l2291_f043f8c07b_5
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2294_fa6268923a_16
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_25, value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = value_22.capacity
                            try:
                                value_22.cells.append(_Cell(value_28))
                                value_30 = len(value_22.cells)
                                value_22.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                if value_22.capacity != value_29:
                                    value_22.owner = object()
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
                            value_31 = local_t2p_l2291_f043f8c07b_5
                            value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l2294_fa6268923a_16
                            value_35 = value_34 + 1.0
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_33, value_36)
                            local_t2p_l2294_fa6268923a_16 = value_37
                        except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l2293_7ff8aea2ec_10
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

def fn_t2p_rt_core_ts_weakMapCall_211679____9b4edd25ca(state, local_t2p_l2381_bec785af05_0, local_t2p_l2382_e4f1ef2514_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapCall_211679____9b4edd25ca"
    with state._heap.frame(state, (local_t2p_l2381_bec785af05_0, local_t2p_l2382_e4f1ef2514_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakMap requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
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

_linked_fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60 = False
def fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60(state, local_t2p_l2415_94af04defd_0, local_t2p_l2416_b193d931da_1):
    "Generated function: fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60"
    global _linked_fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60 = True
    with state._heap.frame(state, (local_t2p_l2415_94af04defd_0, local_t2p_l2416_b193d931da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2415_94af04defd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    try:
                        value_6 = local_t2p_l2415_94af04defd_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[0].append(value_7)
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
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4(state)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2417_81cac4db57_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2417_81cac4db57_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = None
                try:
                    value_12 = local_t2p_l2415_94af04defd_0.get()
                    if value_12.tag != 6:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_11 = value_14
                except PortableFault as value_15:
                    value_10 = value_15
                    value_11 = None
                value_16 = local_t2p_l2417_81cac4db57_8
                value_17 = _Cell(value_16)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, [value_17])
                if value_10 is not None:
                    raise value_10
                value_11._cell(5).value = _storage._store_798546d244897c(value_11._cell(5).value, value_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2415_94af04defd_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2416_b193d931da_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f(state, value_21, value_23, value_24)
                _stmt_stack[-1].append(value_25)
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

_linked_fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e = False
def fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e(state, local_t2p_l2506_34ed1a4d15_0):
    "Generated function: fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e"
    global _linked_fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e = True
    with state._heap.frame(state, (local_t2p_l2506_34ed1a4d15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2506_34ed1a4d15_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                        value_6 = value_5
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_6,))
                        _roots.operands[0].append(value_7)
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
                value_8 = local_t2p_l2506_34ed1a4d15_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2506_34ed1a4d15_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_13)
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
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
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

_linked_fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e = False
def fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, local_t2p_l2566_a0bd36453a_0, local_t2p_l2567_2b1d7feea3_1, local_t2p_l2568_45b3acf7d9_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e"
    global _linked_fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e = True
    with state._heap.frame(state, (local_t2p_l2566_a0bd36453a_0, local_t2p_l2567_2b1d7feea3_1, local_t2p_l2568_45b3acf7d9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2566_a0bd36453a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2567_2b1d7feea3_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                        value_9 = value_8 == 4
                        if value_9:
                            value_11 = local_t2p_l2567_2b1d7feea3_1.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11.tag != 4:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_13)
                            value_10 = value_14
                        else:
                            value_15 = -(1.0)
                            value_10 = value_15
                        local_t2p_l2569_1d1a1e4247_15 = value_10
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l2569_1d1a1e4247_15
                        value_18 = value_17 >= 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l2569_1d1a1e4247_15
                            value_21 = local_t2p_l2566_a0bd36453a_0.get()
                            if value_21.tag != 4:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            value_23 = len(value_22.encode('utf-16-le')) // 2
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_19 = value_26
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
                value_27 = local_t2p_l2566_a0bd36453a_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 != 6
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
            try:
                value_30 = local_t2p_l2566_a0bd36453a_0.get()
                if value_30.tag != 6:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                value_34 = _storage._copy_798546d244897c(value_33, False)
                local_t2p_l2570_dcb02b1c23_34 = value_34
                _roots.scopes[-1].append(local_t2p_l2570_dcb02b1c23_34)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l2570_dcb02b1c23_34
                value_38 = _storage._read_tag_798546d244897c(value_36, _stmt_stack[-1])
                value_39 = value_38 == 1
                if value_39:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l2566_a0bd36453a_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l2567_2b1d7feea3_1.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l2571_ed79840e72_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l2571_ed79840e72_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l2571_ed79840e72_46
                            value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                            value_50 = value_49 != 0
                            value_51 = value_50
                            if value_50:
                                value_52 = local_t2p_l2571_ed79840e72_46
                                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell("enumerable")
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_54, value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_57)
                                value_51 = value_58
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
                value_59 = local_t2p_l2570_dcb02b1c23_34
                value_61 = _storage._read_tag_798546d244897c(value_59, _stmt_stack[-1])
                value_62 = value_61 == 30
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l2567_2b1d7feea3_1.get()
                    _stmt_stack[-1].append(value_64)
                    value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                    value_66 = value_65 == 4
                    value_63 = value_66
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l2570_dcb02b1c23_34
                        if value_67.tag != 30:
                            raise PortableFault(1, None)
                        value_68 = value_67.cells[0].get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l2567_2b1d7feea3_1.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70.tag != 4:
                            raise PortableFault(1, None)
                        value_71 = value_70._read(0)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_69, value_72)
                        local_t2p_l2572_c284b25096_73 = value_73
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l2572_c284b25096_73
                        value_76 = value_75 < 0.0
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
                        value_77 = local_t2p_l2570_dcb02b1c23_34
                        if value_77.tag != 30:
                            raise PortableFault(1, None)
                        value_78 = value_77.cells[0].get()
                        _stmt_stack[-1].append(value_78)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l2572_c284b25096_73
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
                        value_85 = local_t2p_l2568_45b3acf7d9_2.get()
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l2570_dcb02b1c23_34
                value_90 = _storage._read_tag_798546d244897c(value_88, _stmt_stack[-1])
                value_91 = value_90 == 3
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l2567_2b1d7feea3_1.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("length")
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_94, value_95)
                        if value_96:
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
                        value_97 = local_t2p_l2567_2b1d7feea3_1.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _storage._read_tag_37f69ecb266d05(value_97, _roots.operands[-1])
                        value_99 = value_98 == 4
                        if value_99:
                            value_101 = local_t2p_l2567_2b1d7feea3_1.get()
                            _stmt_stack[-1].append(value_101)
                            if value_101.tag != 4:
                                raise PortableFault(1, None)
                            value_102 = value_101._read(0)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_103)
                            value_100 = value_104
                        else:
                            value_105 = -(1.0)
                            value_100 = value_105
                        local_t2p_l2573_0f832ae1f2_105 = value_100
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l2573_0f832ae1f2_105
                        value_108 = value_107 >= 0.0
                        value_109 = value_108
                        if value_108:
                            value_110 = local_t2p_l2573_0f832ae1f2_105
                            value_111 = local_t2p_l2570_dcb02b1c23_34
                            if value_111.tag != 3:
                                raise PortableFault(1, None)
                            value_112 = value_111.cells[0].get()
                            _stmt_stack[-1].append(value_112)
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_110 < value_116
                            value_109 = value_117
                        value_118 = value_109
                        if value_109:
                            value_119 = local_t2p_l2570_dcb02b1c23_34
                            if value_119.tag != 3:
                                raise PortableFault(1, None)
                            value_120 = value_119.cells[1].get()
                            _stmt_stack[-1].append(value_120)
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l2573_0f832ae1f2_105
                            value_123 = value_122
                            if math.isnan(value_123):
                                value_123 = 0
                            elif math.isinf(value_123):
                                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                            else:
                                value_123 = int(value_123)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            if value_124 < 0 or value_124 >= len(value_121.cells):
                                raise PortableFault(1, None)
                            value_125 = value_121.cells[value_124].get()
                            value_118 = value_125
                        if value_118:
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
                value_126 = local_t2p_l2566_a0bd36453a_0.get()
                _stmt_stack[-1].append(value_126)
                if value_126.tag != 6:
                    raise PortableFault(1, None)
                value_127 = value_126._read(0)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l2567_2b1d7feea3_1.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_128, value_131)
                local_t2p_l2574_1685376ba2_132 = value_132
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l2574_1685376ba2_132
                value_135 = value_134 >= 0.0
                value_136 = value_135
                if value_135:
                    value_137 = local_t2p_l2566_a0bd36453a_0.get()
                    if value_137.tag != 6:
                        raise PortableFault(1, None)
                    value_138 = value_137._read(0)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    value_140 = (value_139._fields[3].get() if value_139._addressed & (1 << 3) else value_139._fields[3])
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140.get()
                    value_142 = local_t2p_l2574_1685376ba2_132
                    value_143 = value_142
                    if math.isnan(value_143):
                        value_143 = 0
                    elif math.isinf(value_143):
                        value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                    else:
                        value_143 = int(value_143)
                    value_144 = int(value_143) & ((1 << 64) - 1)
                    if value_144 < 0 or value_144 >= len(value_141.cells):
                        raise PortableFault(1, None)
                    value_145 = value_141.cells[value_144].get()
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145.get()
                    value_147 = (value_146._fields[5].get() if value_146._addressed & (1 << 5) else value_146._fields[5])
                    value_136 = value_147
                return value_136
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

_linked_fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef = False
def fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef(state, local_t2p_l2690_7126d51fa9_0, local_t2p_l2691_ee8c6adba1_1):
    "Generated function: fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef"
    global _linked_fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef = True
    with state._heap.frame(state, (local_t2p_l2690_7126d51fa9_0, local_t2p_l2691_ee8c6adba1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2690_7126d51fa9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    try:
                        value_6 = local_t2p_l2690_7126d51fa9_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[0].append(value_7)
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
                value_8 = local_t2p_l2690_7126d51fa9_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 6:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                _stmt_stack[-1].append(value_11)
                value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: Proxy integrity mutation needs its native profile")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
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
                value_17 = local_t2p_l2690_7126d51fa9_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e(state, value_19)
                value_21 = not (value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l2691_ee8c6adba1_1.get()
                        if value_22:
                            value_23 = "Cannot freeze"
                        else:
                            value_23 = "Cannot seal"
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
                        _stmt_stack[-1].append(value_25)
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
                value_26 = local_t2p_l2690_7126d51fa9_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l2692_e1e290e3f5_29 = value_29
                _roots.scopes[-1].append(local_t2p_l2692_e1e290e3f5_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l2690_7126d51fa9_0.get()
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                value_35 = _storage._copy_798546d244897c(value_34, False)
                local_t2p_l2693_d067ca8720_35 = _roots.bind(_Cell(value_35))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_37 = local_t2p_l2693_d067ca8720_35.get()
                _stmt_stack[-1].append(value_37)
                value_39 = _storage._read_tag_798546d244897c(value_37, _stmt_stack[-1])
                value_40 = value_39 == 3
                if value_40:
                    try:
                        value_41 = None
                        try:
                            value_43 = local_t2p_l2693_d067ca8720_35.get()
                            if value_43.tag != 3:
                                raise PortableFault(1, None)
                            value_44 = value_43.cells[2].get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_42 = value_45
                        except PortableFault as value_46:
                            value_41 = value_46
                            value_42 = None
                        if value_41 is not None:
                            raise value_41
                        value_42._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_47 = local_t2p_l2691_ee8c6adba1_1.get()
                        if value_47:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l2690_7126d51fa9_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3(state, value_50)
                            except (_Return, _Thrown) as _stmt_error:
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
                                try:
                                    local_t2p_l2694_94d6806fe5_51 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_53 = local_t2p_l2694_94d6806fe5_51
                                            value_54 = local_t2p_l2690_7126d51fa9_0.get()
                                            if value_54.tag != 6:
                                                raise PortableFault(1, None)
                                            value_55 = value_54._read(0)
                                            if value_55 is None:
                                                raise PortableFault(1, None)
                                            value_56 = value_55.get()
                                            value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                            if value_57 is None:
                                                raise PortableFault(1, None)
                                            value_58 = value_57.get()
                                            value_59 = len(value_58.cells)
                                            value_60 = int(value_59) & ((1 << 64) - 1)
                                            value_61 = float(value_60)
                                            value_62 = value_53 < value_61
                                            value_63 = value_62
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_63:
                                            break
                                        try:
                                            def value_64():
                                                nonlocal local_t2p_l2694_94d6806fe5_51
                                                try:
                                                    value_65 = None
                                                    try:
                                                        value_67 = local_t2p_l2690_7126d51fa9_0.get()
                                                        if value_67.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67._read(0)
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_69 = value_68.get()
                                                        value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        value_72 = local_t2p_l2694_94d6806fe5_51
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
                                                        if value_75 is None:
                                                            raise PortableFault(1, None)
                                                        value_76 = value_75.get()
                                                        value_66 = value_76
                                                    except PortableFault as value_77:
                                                        value_65 = value_77
                                                        value_66 = None
                                                    if value_65 is not None:
                                                        raise value_65
                                                    value_66._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_64()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_78():
                                                nonlocal local_t2p_l2694_94d6806fe5_51
                                                try:
                                                    value_79 = local_t2p_l2694_94d6806fe5_51
                                                    value_80 = value_79 + 1.0
                                                    local_t2p_l2694_94d6806fe5_51 = value_80
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_78()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    try:
                        value_81 = local_t2p_l2690_7126d51fa9_0.get()
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[0].append(value_82)
                        return value_82
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2695_12184df097_82 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_84 = local_t2p_l2695_12184df097_82
                            value_85 = local_t2p_l2692_e1e290e3f5_29
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = len(value_86.cells)
                            value_88 = int(value_87) & ((1 << 64) - 1)
                            value_89 = float(value_88)
                            value_90 = value_84 < value_89
                            value_91 = value_90
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_91:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = local_t2p_l2692_e1e290e3f5_29
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    value_94 = local_t2p_l2695_12184df097_82
                                    value_95 = value_94
                                    if math.isnan(value_95):
                                        value_95 = 0
                                    elif math.isinf(value_95):
                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                    else:
                                        value_95 = int(value_95)
                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                    if value_96 < 0 or value_96 >= len(value_93.cells):
                                        raise PortableFault(1, None)
                                    value_97 = value_93.cells[value_96].get()
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    local_t2p_l2696_da3bdc5dc8_98 = _roots.bind(_Cell(value_98))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_100 = local_t2p_l2693_d067ca8720_35.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_102 = _storage._read_tag_798546d244897c(value_100, _stmt_stack[-1])
                                    value_103 = value_102 == 30
                                    value_104 = value_103
                                    if value_103:
                                        value_105 = local_t2p_l2696_da3bdc5dc8_98.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _storage._read_tag_37f69ecb266d05(value_105, _roots.operands[-1])
                                        value_107 = value_106 == 4
                                        value_104 = value_107
                                    if value_104:
                                        def value_108():
                                            nonlocal local_t2p_l2695_12184df097_82
                                            _stmt_stack.append([])
                                            try:
                                                value_109 = local_t2p_l2693_d067ca8720_35.get()
                                                _stmt_stack[-1].append(value_109)
                                                if value_109.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_110 = value_109.cells[0].get()
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = local_t2p_l2696_da3bdc5dc8_98.get()
                                                _stmt_stack[-1].append(value_112)
                                                if value_112.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112._read(0)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_111, value_114)
                                                local_t2p_l2697_70b55e7beb_115 = value_115
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_117 = local_t2p_l2697_70b55e7beb_115
                                                value_118 = value_117 >= 0.0
                                                if value_118:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l2693_d067ca8720_35.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        if value_119.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_120 = value_119.cells[0].get()
                                                        _stmt_stack[-1].append(value_120)
                                                        if value_120 is None:
                                                            raise PortableFault(1, None)
                                                        value_121 = value_120.get()
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l2697_70b55e7beb_115
                                                        value_123 = value_122
                                                        if math.isnan(value_123):
                                                            value_123 = 0
                                                        elif math.isinf(value_123):
                                                            value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                                        else:
                                                            value_123 = int(value_123)
                                                        value_124 = int(value_123) & ((1 << 64) - 1)
                                                        if value_124 < 0 or value_124 >= len(value_121.cells):
                                                            raise PortableFault(1, None)
                                                        value_125 = value_121.cells[value_124].get()
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell(True)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_126, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                    with _roots.heap.statement_context:
                                                        value_129 = local_t2p_l2691_ee8c6adba1_1.get()
                                                        if value_129:
                                                            with _roots.heap.statement_context:
                                                                value_130 = local_t2p_l2696_da3bdc5dc8_98.get()
                                                                _stmt_stack[-1].append(value_130)
                                                                if value_130.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_131 = value_130._read(0)
                                                                value_132 = "Cannot redefine property: " + value_131
                                                                value_133 = value_132 + ""
                                                                value_134 = _Cell(value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                _roots.operands[0].append(value_135)
                                                                return (value_135,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        _forwarded = value_108()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l2690_7126d51fa9_0.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136.tag != 6:
                                        raise PortableFault(1, None)
                                    value_137 = value_136._read(0)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l2696_da3bdc5dc8_98.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_138, value_141)
                                    local_t2p_l2698_3ee82b5c41_142 = value_142
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_144 = local_t2p_l2698_3ee82b5c41_142
                                    value_145 = value_144 >= 0.0
                                    if value_145:
                                        def value_146():
                                            nonlocal local_t2p_l2695_12184df097_82, local_t2p_l2698_3ee82b5c41_142
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_147 = local_t2p_l2690_7126d51fa9_0.get()
                                                    if value_147.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147._read(0)
                                                    if value_148 is None:
                                                        raise PortableFault(1, None)
                                                    value_149 = value_148.get()
                                                    value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                                    if value_150 is None:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150.get()
                                                    value_152 = local_t2p_l2698_3ee82b5c41_142
                                                    value_153 = value_152
                                                    if math.isnan(value_153):
                                                        value_153 = 0
                                                    elif math.isinf(value_153):
                                                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                    else:
                                                        value_153 = int(value_153)
                                                    value_154 = int(value_153) & ((1 << 64) - 1)
                                                    if value_154 < 0 or value_154 >= len(value_151.cells):
                                                        raise PortableFault(1, None)
                                                    value_155 = value_151.cells[value_154].get()
                                                    local_t2p_l2699_dcd247604c_155 = value_155
                                                    _roots.scopes[-1].append(local_t2p_l2699_dcd247604c_155)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_157 = local_t2p_l2691_ee8c6adba1_1.get()
                                                    value_158 = value_157
                                                    if value_157:
                                                        value_159 = local_t2p_l2699_dcd247604c_155
                                                        if value_159 is None:
                                                            raise PortableFault(1, None)
                                                        value_160 = value_159.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = (value_160._fields[4].get() if value_160._addressed & (1 << 4) else value_160._fields[4])
                                                        value_162 = not (value_161)
                                                        value_158 = value_162
                                                    if value_158:
                                                        with _roots.heap.statement_context:
                                                            value_163 = local_t2p_l2699_dcd247604c_155
                                                            if value_163 is None:
                                                                raise PortableFault(1, None)
                                                            value_164 = value_163.get()
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = (value_164._fields[8].get() if value_164._addressed & (1 << 8) else value_164._fields[8])
                                                            value_166 = value_165 == ""
                                                            if value_166:
                                                                with _roots.heap.statement_context:
                                                                    value_167 = None
                                                                    try:
                                                                        value_169 = local_t2p_l2699_dcd247604c_155
                                                                        if value_169 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_170 = value_169.get()
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_168 = value_170
                                                                    except PortableFault as value_171:
                                                                        value_167 = value_171
                                                                        value_168 = None
                                                                    value_172 = local_t2p_l2690_7126d51fa9_0.get()
                                                                    _stmt_stack[-1].append(value_172)
                                                                    if value_172.tag != 6:
                                                                        raise PortableFault(1, None)
                                                                    value_173 = value_172._read(0)
                                                                    _stmt_stack[-1].append(value_173)
                                                                    value_174 = _Cell(value_173)
                                                                    _stmt_stack[-1].append(value_174)
                                                                    value_175 = local_t2p_l2699_dcd247604c_155
                                                                    value_176 = _Cell(value_175)
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, value_174, value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    if value_167 is not None:
                                                                        raise value_167
                                                                    value_168._cell(1).value = _storage._store_37f69ecb266d05(value_168._cell(1).value, value_177)
                                                            else:
                                                                pass
                                                        try:
                                                            value_178 = None
                                                            try:
                                                                value_180 = local_t2p_l2699_dcd247604c_155
                                                                if value_180 is None:
                                                                    raise PortableFault(1, None)
                                                                value_181 = value_180.get()
                                                                value_179 = value_181
                                                            except PortableFault as value_182:
                                                                value_178 = value_182
                                                                value_179 = None
                                                            if value_178 is not None:
                                                                raise value_178
                                                            value_179._cell(6).value = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_183 = local_t2p_l2696_da3bdc5dc8_98.get()
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = _storage._read_tag_37f69ecb266d05(value_183, _roots.operands[-1])
                                                            value_185 = value_184 == 4
                                                            if value_185:
                                                                with _roots.heap.statement_context:
                                                                    value_186 = local_t2p_l2690_7126d51fa9_0.get()
                                                                    _stmt_stack[-1].append(value_186)
                                                                    if value_186.tag != 6:
                                                                        raise PortableFault(1, None)
                                                                    value_187 = value_186._read(0)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell(value_187)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = local_t2p_l2696_da3bdc5dc8_98.get()
                                                                    _stmt_stack[-1].append(value_189)
                                                                    if value_189.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_190 = value_189._read(0)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_disconnectArgumentAlias_2_378a27326c(state, value_188, value_191)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                                try:
                                                    value_193 = None
                                                    try:
                                                        value_195 = local_t2p_l2699_dcd247604c_155
                                                        if value_195 is None:
                                                            raise PortableFault(1, None)
                                                        value_196 = value_195.get()
                                                        value_194 = value_196
                                                    except PortableFault as value_197:
                                                        value_193 = value_197
                                                        value_194 = None
                                                    if value_193 is not None:
                                                        raise value_193
                                                    value_194._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_146()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_198 = local_t2p_l2695_12184df097_82
                                value_199 = value_198 + 1.0
                                local_t2p_l2695_12184df097_82 = value_199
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
                value_200 = local_t2p_l2690_7126d51fa9_0.get()
                value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                _roots.operands[0].append(value_201)
                return value_201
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

_linked_fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa = False
def fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa(state, local_t2p_l2700_963f2ce52c_0, local_t2p_l2701_0416e5801a_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa"
    global _linked_fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa = True
    with state._heap.frame(state, (local_t2p_l2700_963f2ce52c_0, local_t2p_l2701_0416e5801a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2700_963f2ce52c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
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
                value_6 = local_t2p_l2700_963f2ce52c_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6.tag != 6:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                value_12 = value_11 == 1
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: Proxy integrity queries need their native profile")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l2700_963f2ce52c_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 6:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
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
                value_19 = local_t2p_l2700_963f2ce52c_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2702_74a5f46753_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2702_74a5f46753_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l2700_963f2ce52c_0.get()
                if value_24.tag != 6:
                    raise PortableFault(1, None)
                value_25 = value_24._read(0)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                value_28 = _storage._copy_798546d244897c(value_27, False)
                local_t2p_l2703_35e1611b86_28 = _roots.bind(_Cell(value_28))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_30 = local_t2p_l2703_35e1611b86_28.get()
                _stmt_stack[-1].append(value_30)
                value_32 = _storage._read_tag_798546d244897c(value_30, _stmt_stack[-1])
                value_33 = value_32 == 3
                if value_33:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l2704_e3d5486f4a_33 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_35 = local_t2p_l2704_e3d5486f4a_33
                                    value_36 = local_t2p_l2703_35e1611b86_28.get()
                                    if value_36.tag != 3:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.cells[1].get()
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = len(value_38.cells)
                                    value_40 = int(value_39) & ((1 << 64) - 1)
                                    value_41 = float(value_40)
                                    value_42 = value_35 < value_41
                                    value_43 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_43:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l2703_35e1611b86_28.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44.tag != 3:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.cells[1].get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l2704_e3d5486f4a_33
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
                                        value_51 = value_50
                                        if value_50:
                                            value_52 = local_t2p_l2703_35e1611b86_28.get()
                                            _stmt_stack[-1].append(value_52)
                                            if value_52.tag != 3:
                                                raise PortableFault(1, None)
                                            value_53 = value_52.cells[2].get()
                                            _stmt_stack[-1].append(value_53)
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                                            value_56 = not (value_55)
                                            value_57 = value_56
                                            if not value_56:
                                                value_58 = local_t2p_l2701_0416e5801a_1.get()
                                                value_59 = value_58
                                                if value_58:
                                                    value_60 = local_t2p_l2703_35e1611b86_28.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    if value_60.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60.cells[2].get()
                                                    _stmt_stack[-1].append(value_61)
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                                    value_64 = not (value_63)
                                                    value_59 = value_64
                                                value_57 = value_59
                                            value_51 = value_57
                                        if value_51:
                                            def value_65():
                                                nonlocal local_t2p_l2704_e3d5486f4a_33
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(False)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_65()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_66 = local_t2p_l2704_e3d5486f4a_33
                                        value_67 = value_66 + 1.0
                                        local_t2p_l2704_e3d5486f4a_33 = value_67
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2705_9b2d67f8e4_67 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_69 = local_t2p_l2705_9b2d67f8e4_67
                            value_70 = local_t2p_l2702_74a5f46753_22
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            value_72 = len(value_71.cells)
                            value_73 = int(value_72) & ((1 << 64) - 1)
                            value_74 = float(value_73)
                            value_75 = value_69 < value_74
                            value_76 = value_75
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_76:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_77 = local_t2p_l2702_74a5f46753_22
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    value_79 = local_t2p_l2705_9b2d67f8e4_67
                                    value_80 = value_79
                                    if math.isnan(value_80):
                                        value_80 = 0
                                    elif math.isinf(value_80):
                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                    else:
                                        value_80 = int(value_80)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    if value_81 < 0 or value_81 >= len(value_78.cells):
                                        raise PortableFault(1, None)
                                    value_82 = value_78.cells[value_81].get()
                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                    local_t2p_l2706_55f5b296e8_83 = _roots.bind(_Cell(value_83))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_85 = local_t2p_l2703_35e1611b86_28.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_87 = _storage._read_tag_798546d244897c(value_85, _stmt_stack[-1])
                                    value_88 = value_87 == 30
                                    value_89 = value_88
                                    if value_88:
                                        value_90 = local_t2p_l2706_55f5b296e8_83.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _storage._read_tag_37f69ecb266d05(value_90, _roots.operands[-1])
                                        value_92 = value_91 == 4
                                        value_89 = value_92
                                    if value_89:
                                        def value_93():
                                            nonlocal local_t2p_l2705_9b2d67f8e4_67
                                            _stmt_stack.append([])
                                            try:
                                                value_94 = local_t2p_l2703_35e1611b86_28.get()
                                                _stmt_stack[-1].append(value_94)
                                                if value_94.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_95 = value_94.cells[0].get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l2706_55f5b296e8_83.get()
                                                _stmt_stack[-1].append(value_97)
                                                if value_97.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_98 = value_97._read(0)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_96, value_99)
                                                local_t2p_l2707_133509a3b6_100 = value_100
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_102 = local_t2p_l2707_133509a3b6_100
                                                value_103 = value_102 >= 0.0
                                                if value_103:
                                                    with _roots.heap.statement_context:
                                                        value_104 = local_t2p_l2703_35e1611b86_28.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        if value_104.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_105 = value_104.cells[0].get()
                                                        _stmt_stack[-1].append(value_105)
                                                        if value_105 is None:
                                                            raise PortableFault(1, None)
                                                        value_106 = value_105.get()
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l2707_133509a3b6_100
                                                        value_108 = value_107
                                                        if math.isnan(value_108):
                                                            value_108 = 0
                                                        elif math.isinf(value_108):
                                                            value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                                        else:
                                                            value_108 = int(value_108)
                                                        value_109 = int(value_108) & ((1 << 64) - 1)
                                                        if value_109 < 0 or value_109 >= len(value_106.cells):
                                                            raise PortableFault(1, None)
                                                        value_110 = value_106.cells[value_109].get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(True)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_111, value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l2701_0416e5801a_1.get()
                                                        if value_114:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        value_93()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l2700_963f2ce52c_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    if value_115.tag != 6:
                                        raise PortableFault(1, None)
                                    value_116 = value_115._read(0)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l2706_55f5b296e8_83.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_117, value_120)
                                    local_t2p_l2708_7eb380109d_121 = value_121
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_123 = local_t2p_l2708_7eb380109d_121
                                    value_124 = value_123 >= 0.0
                                    if value_124:
                                        def value_125():
                                            nonlocal local_t2p_l2705_9b2d67f8e4_67, local_t2p_l2708_7eb380109d_121
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_126 = local_t2p_l2700_963f2ce52c_0.get()
                                                    if value_126.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_126._read(0)
                                                    if value_127 is None:
                                                        raise PortableFault(1, None)
                                                    value_128 = value_127.get()
                                                    value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                                                    if value_129 is None:
                                                        raise PortableFault(1, None)
                                                    value_130 = value_129.get()
                                                    value_131 = local_t2p_l2708_7eb380109d_121
                                                    value_132 = value_131
                                                    if math.isnan(value_132):
                                                        value_132 = 0
                                                    elif math.isinf(value_132):
                                                        value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                                    else:
                                                        value_132 = int(value_132)
                                                    value_133 = int(value_132) & ((1 << 64) - 1)
                                                    if value_133 < 0 or value_133 >= len(value_130.cells):
                                                        raise PortableFault(1, None)
                                                    value_134 = value_130.cells[value_133].get()
                                                    local_t2p_l2709_eb56a9f3e5_134 = value_134
                                                    _roots.scopes[-1].append(local_t2p_l2709_eb56a9f3e5_134)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_136 = local_t2p_l2709_eb56a9f3e5_134
                                                    if value_136 is None:
                                                        raise PortableFault(1, None)
                                                    value_137 = value_136.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = (value_137._fields[7].get() if value_137._addressed & (1 << 7) else value_137._fields[7])
                                                    value_139 = value_138
                                                    if not value_138:
                                                        value_140 = local_t2p_l2701_0416e5801a_1.get()
                                                        value_141 = value_140
                                                        if value_140:
                                                            value_142 = local_t2p_l2709_eb56a9f3e5_134
                                                            if value_142 is None:
                                                                raise PortableFault(1, None)
                                                            value_143 = value_142.get()
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = (value_143._fields[4].get() if value_143._addressed & (1 << 4) else value_143._fields[4])
                                                            value_145 = not (value_144)
                                                            value_141 = value_145
                                                        value_146 = value_141
                                                        if value_141:
                                                            value_147 = local_t2p_l2709_eb56a9f3e5_134
                                                            if value_147 is None:
                                                                raise PortableFault(1, None)
                                                            value_148 = value_147.get()
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = (value_148._fields[6].get() if value_148._addressed & (1 << 6) else value_148._fields[6])
                                                            value_146 = value_149
                                                        value_139 = value_146
                                                    if value_139:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_125()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_150 = local_t2p_l2705_9b2d67f8e4_67
                                value_151 = value_150 + 1.0
                                local_t2p_l2705_9b2d67f8e4_67 = value_151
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

_linked_fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a = False
def fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a(state, local_t2p_l2719_2e5d3ec7e6_0, local_t2p_l2720_85a5ab0bdf_1):
    "Generated function: fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a"
    global _linked_fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a, unit_232313f05355, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_objectPreventExtensions_2_1088b20e3a = True
    with state._heap.frame(state, (local_t2p_l2719_2e5d3ec7e6_0, local_t2p_l2720_85a5ab0bdf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2720_85a5ab0bdf_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2721_d5b2e90a01_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2721_d5b2e90a01_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2721_d5b2e90a01_6
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e(state, value_10)
                if value_11:
                    value_13 = local_t2p_l2721_d5b2e90a01_6
                    value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_12 = value_14
                else:
                    value_15 = _Cell("Cannot prevent extensions")
                    _stmt_stack[-1].append(value_15)
                    value_16 = fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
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

_linked_fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167 = False
def fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167(state, local_t2p_l2878_02cfe5e390_0, local_t2p_l2879_a3a324f11c_1, local_t2p_l2880_e3fd7a56c0_2, local_t2p_l2881_34a726802b_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167"
    global _linked_fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167 = True
    with state._heap.frame(state, (local_t2p_l2878_02cfe5e390_0, local_t2p_l2879_a3a324f11c_1, local_t2p_l2880_e3fd7a56c0_2, local_t2p_l2881_34a726802b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2879_a3a324f11c_1.get()
                value_6 = local_t2p_l2880_e3fd7a56c0_2.get()
                value_7 = value_5 >= value_6
                if value_7:
                    try:
                        if 0.0 == 0.0:
                            value_8 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_8 = 0.0 / 0.0
                        return value_8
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
                local_t2p_l2882_d7691964a6_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_10 = local_t2p_l2879_a3a324f11c_1.get()
                    local_t2p_l2883_26a18b66a6_10 = value_10
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l2883_26a18b66a6_10
                            value_13 = local_t2p_l2880_e3fd7a56c0_2.get()
                            value_14 = value_12 < value_13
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
                                value_16 = local_t2p_l2878_02cfe5e390_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2883_26a18b66a6_10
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
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l2881_34a726802b_3.get()
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitValue_267313____355028ecdf(state, value_22, value_24)
                                local_t2p_l2884_5eae0c7da6_25 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2884_5eae0c7da6_25
                                value_28 = value_27 < 0.0
                                if value_28:
                                    try:
                                        if 0.0 == 0.0:
                                            value_29 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_29 = 0.0 / 0.0
                                        return value_29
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
                                value_30 = local_t2p_l2882_d7691964a6_8
                                value_31 = local_t2p_l2881_34a726802b_3.get()
                                value_32 = value_30 * value_31
                                value_33 = local_t2p_l2884_5eae0c7da6_25
                                value_34 = value_32 + value_33
                                local_t2p_l2882_d7691964a6_8 = value_34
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
                                value_35 = local_t2p_l2883_26a18b66a6_10
                                value_36 = value_35 + 1.0
                                local_t2p_l2883_26a18b66a6_10 = value_36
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
                value_37 = local_t2p_l2882_d7691964a6_8
                return value_37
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

_linked_fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2 = False
def fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2(state, local_t2p_l2961_d12fe6e4bb_0, local_t2p_l2962_c6d30f3e06_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2"
    global _linked_fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsInteger_276216____e481c578e2 = True
    with state._heap.frame(state, (local_t2p_l2961_d12fe6e4bb_0, local_t2p_l2962_c6d30f3e06_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2962_c6d30f3e06_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2963_2048be8036_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2963_2048be8036_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2963_2048be8036_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2963_2048be8036_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_232313f05355.fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l2963_2048be8036_6
                    if value_17.tag != 3:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if 1.0 == 0.0:
                        value_19 = float('nan')
                    else:
                        try:
                            value_19 = math.fmod(value_18, 1.0)
                        except ValueError:
                            value_19 = float('nan')
                    value_20 = value_19 == 0.0
                    value_16 = value_20
                value_21 = value_16
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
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

_linked_fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d = False
def fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_293300____9013f23b8d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_t2p_top_184016_done___ini_3162c3a654(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184016_done___ini_3162c3a654"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_184016____7c6f156aa7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e = False
def fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568 = False
def fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41 = False
def fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_184983____27bdfb8945(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa = False
def fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f = False
def fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_186399_done___ini_a9d6dc378f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9 = False
def fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186491_done___ini_41179dafb9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b = False
def fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9 = False
def fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_292669_done___ini_30998c6ec9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_typeErrorClassCache_11942_b55a662292(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3(state)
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
